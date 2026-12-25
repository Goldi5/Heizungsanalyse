"""Raumkennzahlen: Soll-Abweichung, Aufheizzeit, Rangliste (reines Python).

Grundlage sind Stichproben aus dem laufenden Betrieb (Standard: alle
fünf Minuten). Die Kennzahlen sind deshalb ausdrücklich stichprobenbasiert
und keine sekundengenaue Auswertung.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import datetime, timedelta

from .heating_curve import percentile


@dataclass(slots=True, frozen=True)
class RoomReading:
    """Eine Stichprobe eines Raums."""

    at: datetime
    room_id: str
    current_c: float
    target_c: float
    circuit: str | None = None
    valve: float | None = None
    window_open: bool = False
    heating: bool | None = None  # None: das Entity meldet es nicht (z. B. Fußboden ohne Thermostat)
    default_target: bool = False  # Soll ist nur der Standardwert, niemand hat ihn eingestellt

    @property
    def deviation(self) -> float:
        return self.current_c - self.target_c


@dataclass(slots=True, frozen=True)
class RoomDeviation:
    """Median, P90 und Zeitanteile der Soll-Abweichung."""

    median: float | None
    p90: float | None
    under_share: float | None
    over_share: float | None
    samples: int
    window_share: float | None = None  # Zeitanteil, der wegen offenem Fenster nicht gewertet wurde
    passive_over_share: float | None = None  # Anteil von „zu warm“, in dem der Raum gar nicht geheizt wurde
    default_target: bool = False  # Soll ist nur ein Standardwert (Stand der letzten Stichprobe)

    def as_dict(self) -> dict[str, float | int | None]:
        return {
            "median": self.median,
            "p90": self.p90,
            "under_share": self.under_share,
            "over_share": self.over_share,
            "samples": self.samples,
        }


def _median(values: Sequence[float]) -> float:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def deviation_stats(readings: Sequence[RoomReading], *, tolerance: float = 1.0) -> RoomDeviation:
    """Abweichung Ist minus Soll.

    ``under``/``over`` zählen Stichproben, die mehr als ``tolerance`` Kelvin
    unter bzw. über dem Soll liegen, als Zeitanteil aller Stichproben.
    """
    values = [reading.deviation for reading in readings]
    if not values:
        return RoomDeviation(None, None, None, None, 0)
    under = sum(1 for value in values if value < -tolerance) / len(values)
    over = sum(1 for value in values if value > tolerance) / len(values)
    p90 = percentile(values, 90)
    return RoomDeviation(
        median=round(_median(values), 2),
        p90=None if p90 is None else round(p90, 2),
        under_share=round(under, 3),
        over_share=round(over, 3),
        samples=len(values),
    )


RECOVERY = timedelta(hours=6)  # so lange darf ein Raum nach dem Lüften brauchen, bis er wieder zählt
HEAT_MEMORY = timedelta(hours=3)  # so lange nach dem Heizen gilt „zu warm“ noch als Folge der Heizung


def judged_stats(readings: Sequence[RoomReading], *, tolerance: float = 1.0) -> RoomDeviation:
    """Abweichung, wie sie der Heizung zugerechnet werden kann (Grundlage der Raumhinweise).

    * Offenes Fenster zählt nicht, ebenso die Zeit danach, bis der Raum sein Soll wieder
      erreicht hat (höchstens ``RECOVERY``) – sonst wird aus Lüften „Heizkörper zu schwach“.
    * ``passive_over_share`` sagt, wie oft ein zu warmer Raum gar nicht geheizt wurde: nach einer
      Absenkung oder durch Sonne und Nachbarräume. Daran kann die Heizung nichts ändern.
    """
    ordered = sorted(readings, key=lambda item: item.at)
    if not ordered:
        return RoomDeviation(None, None, None, None, 0)
    counted: list[RoomReading] = []
    closed_at: datetime | None = None
    window_before = False
    last_heat: datetime | None = None
    over = passive = 0
    for reading in ordered:
        if reading.heating:
            last_heat = reading.at
        if reading.window_open:
            window_before = True
            closed_at = None
            continue
        if window_before:
            window_before = False
            closed_at = reading.at
        if closed_at is not None:
            if reading.deviation < -tolerance and reading.at - closed_at < RECOVERY:
                continue
            closed_at = None
        counted.append(reading)
        if reading.deviation > tolerance:
            over += 1
            if reading.heating is False and (last_heat is None or reading.at - last_heat > HEAT_MEMORY):
                passive += 1
    base = deviation_stats(counted, tolerance=tolerance)
    return replace(
        base,
        window_share=round(1 - len(counted) / len(ordered), 3),
        passive_over_share=round(passive / over, 3) if over else None,
        default_target=ordered[-1].default_target,
    )


def is_passive_warm(stats: RoomDeviation) -> bool:
    """Zu warm, aber überwiegend ohne Zutun der Heizung."""
    return (stats.median or 0) > 0 and (stats.passive_over_share or 0) >= 0.5


def heating_up_times(
    readings: Sequence[RoomReading],
    *,
    trigger: float = 0.3,
    tolerance: float = 0.5,
    max_minutes: float = 360.0,
    min_gap: float = 1.0,
) -> list[float]:
    """Zeit bis zum Erreichen des neuen Solls nach einer Sollwert-Anhebung.

    Flankenerkennung: Steigt das Soll um mindestens ``trigger`` Kelvin, läuft
    die Messung, bis Ist mindestens ``target - tolerance`` erreicht. Wird das
    Ziel nicht innerhalb von ``max_minutes`` erreicht oder sinkt das Soll
    wieder, entfällt der Versuch. Gezählt wird nur, wenn der Raum beim Anheben
    mindestens ``min_gap`` Kelvin unter dem neuen Soll lag – sonst zählt jedes
    kleine Nachstellen (z. B. Vorheizen um 0,5 K) als „nach 5 Minuten warm“.
    """
    ordered = sorted(readings, key=lambda item: item.at)
    results: list[float] = []
    start: datetime | None = None
    goal: float | None = None
    previous_target: float | None = None

    for reading in ordered:
        if previous_target is not None and reading.target_c - previous_target >= trigger:
            if reading.target_c - reading.current_c >= min_gap:
                start = reading.at
                goal = reading.target_c
            else:
                start = None
                goal = None
        previous_target = reading.target_c

        if start is None or goal is None:
            continue

        if reading.target_c < goal - trigger:
            start = None
            goal = None
            continue

        elapsed = (reading.at - start).total_seconds() / 60
        if elapsed > max_minutes:
            start = None
            goal = None
            continue
        if reading.current_c >= goal - tolerance and elapsed > 0:
            results.append(round(elapsed, 1))
            start = None
            goal = None

    return results


def median_heating_up(minutes: Sequence[float]) -> float | None:
    """Median der Aufheizzeiten in Minuten."""
    if not minutes:
        return None
    return round(_median(minutes), 1)


def rank_rooms(stats: Mapping[str, RoomDeviation]) -> list[tuple[str, float]]:
    """Räume nach Median-Abweichung, kalt zuerst (nur mit Stichproben)."""
    scored = [(room_id, result.median) for room_id, result in stats.items() if result.median is not None]
    return sorted(scored, key=lambda item: item[1])


def circuit_ranking(
    stats: Mapping[str, RoomDeviation],
    circuit_of: Mapping[str, str | None],
) -> dict[str, dict[str, float | int | None]]:
    """Je Kreis die mittlere Raum-Abweichung aus den Raum-Medianen."""
    grouped: dict[str, list[float]] = {}
    counts: dict[str, int] = {}
    for room_id, result in stats.items():
        circuit = circuit_of.get(room_id)
        if circuit is None or result.median is None:
            continue
        grouped.setdefault(circuit, []).append(result.median)
        counts[circuit] = counts.get(circuit, 0) + result.samples

    return {
        circuit: {
            "median": round(sum(values) / len(values), 2),
            "rooms": len(values),
            "samples": counts[circuit],
        }
        for circuit, values in sorted(grouped.items())
    }


_INACTIVE = ("off", "unavailable", "unknown")


def _num(value) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if number == number else None  # NaN aussortieren


def climate_flags(attrs: dict | None) -> tuple[bool, bool | None, bool]:
    """Fenster offen, „heizt gerade“ (``None``: wird nicht gemeldet) und „Soll ist nur Standardwert“."""
    attrs = attrs or {}
    window = attrs.get("window_open") is True or attrs.get("paused_by_window") is True
    action = attrs.get("hvac_action")
    heating = None if action is None else str(action) in ("heating", "preheating")
    settings = attrs.get("settings")
    default_target = (
        attrs.get("monitor") is True and isinstance(settings, Mapping) and settings.get("comfort_configured") is False
    )
    return window, heating, default_target


def climate_values(state: str | None, attrs: dict | None) -> tuple[float, float, float | None] | None:
    """Ist, Soll und Ventilöffnung aus einem Klima-Entity.

    Raumklima-Räume (erkennbar am Attribut ``plan_reason``) liefern den echten
    Raumfühler, das wirksame Soll und die Ventilöffnung. Räume im Beobachtungsmodus
    (Fußboden ohne Thermostat) haben den Zustand „unknown“ und kein ``temperature`` –
    dort gilt die Komforttemperatur als Soll.
    """
    attrs = attrs or {}
    raumklima = "plan_reason" in attrs
    if state == "off" or (state in _INACTIVE and not (raumklima and attrs.get("monitor"))):
        return None
    current = _num(attrs.get("current_temperature"))
    target = _num(attrs.get("temperature"))
    if target is None and raumklima:
        target = _num(attrs.get("effective_target"))
        if target is None and attrs.get("monitor"):
            target = _num(attrs.get("comfort_temperature"))
    if current is None or target is None:
        return None
    valve = _num(attrs.get("valve_position")) if raumklima else None  # Prozent, Mittel aller Ventile
    return current, target, valve
