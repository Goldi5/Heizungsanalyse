"""Raumbewertung ohne offene Fenster und ohne Fremdwärme."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from hz.analysis.curve_advice import advise
from hz.analysis.findings import FindingsInput, evaluate
from hz.analysis.rooms import RoomReading, climate_flags, is_passive_warm, judged_stats

T0 = datetime(2026, 12, 20, tzinfo=UTC)


def _series(*parts: tuple[float, dict]) -> list[RoomReading]:
    """Abschnitte (Stunden, Werte) im 5-Minuten-Raster."""
    out: list[RoomReading] = []
    for hours, values in parts:
        for _ in range(int(hours * 12)):
            out.append(RoomReading(at=T0 + timedelta(minutes=5 * len(out)), room_id="r", **values))
    return out


def _ids(readings: list[RoomReading]) -> set[str]:
    return {f.id for f in evaluate(FindingsInput(room_stats={"r": judged_stats(readings)}))}


OK = {"current_c": 20.0, "target_c": 20.0, "heating": True}
OPEN = {"current_c": 12.0, "target_c": 20.0, "heating": False, "window_open": True}
COLD = {"current_c": 17.0, "target_c": 20.0, "heating": True}


def test_offenes_fenster_und_aufheizen_zaehlen_nicht() -> None:
    readings = _series((20, OK), (30, OPEN), (3, COLD), (10, OK))
    stats = judged_stats(readings)
    assert stats.median == 0.0
    assert stats.under_share == 0.0
    assert stats.window_share == round(33 / 63, 3)
    assert _ids(readings) == set()


def test_bleibt_der_raum_nach_dem_lueften_kalt_zaehlt_es_doch() -> None:
    readings = _series((1, OPEN), (30, COLD))
    assert judged_stats(readings).samples == 24 * 12
    assert "F04" in _ids(readings)


def test_warm_ohne_heizung_ist_kein_hinweis() -> None:
    readings = _series((48, {"current_c": 20.1, "target_c": 15.0, "heating": False}))
    assert is_passive_warm(judged_stats(readings))
    assert _ids(readings) == set()


def test_warm_durch_heizung_bleibt_ein_hinweis() -> None:
    warm = {"current_c": 22.0, "target_c": 20.0}
    readings = _series(*[(1, {**warm, "heating": i % 2 == 0}) for i in range(48)])
    assert _ids(readings) == {"F05"}


def test_ohne_heizmeldung_wie_bisher() -> None:
    assert _ids(_series((24, {"current_c": 22.0, "target_c": 20.0}))) == {"F05"}


def test_standard_soll_wird_nicht_bewertet() -> None:
    assert _ids(_series((24, {"current_c": 24.0, "target_c": 20.0, "default_target": True}))) == set()


def test_climate_flags() -> None:
    assert climate_flags(None) == (False, None, False)
    assert climate_flags({"hvac_action": "idle", "paused_by_window": True}) == (True, False, False)
    assert climate_flags({"hvac_action": "heating", "window_open": False}) == (False, True, False)
    assert climate_flags({"monitor": True, "settings": {"comfort_configured": False}}) == (False, None, True)
    assert climate_flags({"monitor": False, "settings": {"comfort_configured": False}})[2] is False


def test_assistent_laesst_nicht_bewertete_raeume_weg() -> None:
    day = {"key": "number.tag", "circuit": "hk", "field": "room_day", "value": 22.0, "min": 16.0, "max": 25.0}
    warm = {"median": 4.5, "under_share": 0.0, "samples": 2000}
    room = {"name": "Bad", "circuit": "hk", "circuit_name": "HK", "deviation": warm}
    assert advise([room], [day])[0]["action"] == "lower"
    assert advise([{**room, "judged": {**warm, "reason": "not_heated"}}], [day]) == []
