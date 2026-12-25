# Hinweise (Findings)

Jedes Finding nennt Regel, Schwere, Messwerte und Zeitfenster. Es ist ein
Hinweis, keine Handlungsanweisung an die Anlage; die Integration steuert
nichts. Fehlen Messwerte, entsteht kein Finding.

Ausgabe: `sensor.heizungsanalyse_findings` (Anzahl, Details als Attribute) und
Ereignis `heizungsanalyse_findings`, wenn sich das Ergebnis ändert.

## Regeln

| ID | Regel | Schwere | Datengrundlage |
|---|---|---|---|
| F01 | Median Ist−Soll-Vorlauf über 7 Tage größer als Schwelle | warning | Stundenstatistik Vorlauf/Soll |
| F02 | Starts pro Tag über Schwelle (Außentemperatur über 0 °C) oder Laufzeit je Zyklus unter Schwelle | warning | Zähler + Tagesproben |
| F03 | Pumpen-Leerlaufanteil eines Kreises über Schwelle | warning | Stichproben Pumpe/Verdichter |
| F04 | Raum-Median mehr als Schwelle unter Soll, ohne Zeiten mit offenem Fenster | warning | Stichproben Climate |
| F05 | Raum-Median mehr als Schwelle über Soll, sofern der Raum dabei geheizt wurde | warning | Stichproben Climate |
| F06 | Heizstab-Laufzeit pro Tag über Schwelle | info | Tagesmittel des Status-Sensors |
| F07 | Zwei gemappte Sensoren liefern identische Tagesmittel (mind. 7 Tage) | info | Tagesmittel |
| F08 | Pflichtquelle länger als 1 Stunde `unavailable`/`unknown` | warning | Zustand + `last_changed` |
| F09 | Abtau-Stunden pro Tag über Schwelle, nur bei 0–7 °C Außentemperatur | info | Tagesmittel des Status-Sensors |
| F10 | COP weicht mehr als Schwelle von der eigenen Kennlinie ab (ab 7 Tagen) | info | COP-Fenster + Kennlinie |
| F11 | Mischer-Impulse pro Tag eines Kreises über Schwelle | info | Stichproben Mischer |
| F12 | Pflichtquelle liefert keine Langzeitstatistik | info | Tagesabfrage |
| F13 | Ersatzstromquelle aktiv oder Abweichung Primär/Ersatz über Schwelle | warning | Tagesmengen |
| F14 | Spreizung der Wärmepumpe (WP-Vorlauf − WP-Rücklauf, nur Laufstunden) im Median unter `spread_min_k` oder über `spread_max_k`, ab 24 Laufstunden | info | Stundenstatistik + Verdichterlauf |

F09 ist eine Näherung: die Statistik eines Binärsensors liefert Stunden, keine
Schaltvorgänge. Deshalb heißt die Regel "Abtau-Stunden", nicht "Abtauungen".

### Was bei Räumen nicht zählt

F04, F05, F17 und der Heizkurven-Assistent werten nur Zeiten, für die die
Heizung etwas kann:

- **Offenes Fenster** (`window_open` oder `paused_by_window` am Climate-Entity):
  Diese Zeit zählt nicht. Danach zählt der Raum erst wieder, wenn er bis auf
  1 K an sein Soll heran ist, spätestens nach 6 Stunden.
- **Zu warm ohne Heizen:** Meldet der Thermostat seit mehr als 3 Stunden kein
  Heizen (`hvac_action`), kommt die Wärme von Sonne, Nachbarräumen oder aus der
  Zeit vor der Absenkung. Überwiegt das, entsteht kein „zu warm“.
- **Kein Soll eingestellt:** Beobachtungsräume aus Raumklima ohne eigene
  Komforttemperatur haben nur den Standardwert. Sie werden nicht bewertet.

Der Sensor „Abweichung“ und die Uhrzeiten-Grafik zeigen weiter alle Messwerte.
Thermostate, die Fenster oder Heizbetrieb nicht melden, werden wie bisher
bewertet.

## Schwellen

Standardeinstellungen (Platzhalter, im Optionsdialog änderbar):

| Feld | Standard |
|---|---|
| `flow_deviation_k` | 2.0 |
| `starts_per_day` | 12.0 |
| `runtime_minutes` | 20.0 |
| `pump_idle_share` | 0.4 |
| `room_deviation_k` | 1.0 |
| `aux_hours_per_day` | 1.0 |
| `defrost_hours_per_day` | 2.0 |
| `cop_curve_deviation` | 0.15 |
| `mixer_pulses_per_day` | 12.0 |
| `power_source_deviation` | 0.15 |
| `spread_min_k` | 3.0 |
| `spread_max_k` | 8.0 |

Die Werte sind Startpunkte aus dem Arbeitsauftrag und mit realen Daten zu
kalibrieren. Eine Schwelle zu erhöhen entfernt Hinweise, sie verbessert die
Anlage nicht.

## Texte

Die Hinweistexte liegen zweisprachig in `findings_text.py`, weil Home Assistant
für freie Attribute keinen Übersetzungsplatz in den Strings-Dateien anbietet.
Der Sensor wählt die Sprache aus `hass.config.language`; unbekannte Sprachen
fallen auf Deutsch zurück.

## Grenzen

- Kein Finding ohne Messwerte. Fehlt eine Quelle, bleibt die Regel stumm.
- F07 prüft nur identische Tagesmittel, keine sekundengleichen Kurven.
- F10 braucht mindestens sieben COP-Tage und einen belegten Kennlinien-Bin.
- F03/F04/F05/F11 beruhen auf Stichproben im Fünf-Minuten-Takt.
