# Heizungsanalyse

Home-Assistant-Custom-Integration zur **Beobachtung und Auswertung**
einer Wärmepumpenheizung. Sie liest vorhandene Entities und
Recorder-Statistiken, berechnet Kennzahlen (COP, Taktung, Vorlauf-Abweichung,
Raumkomfort, Pumpen- und Mischerverhalten) und leitet Hinweise mit Beleg ab.

**Die Integration steuert nichts von selbst.** Sie liest nur – mit einer
bewussten Ausnahme: Unter *Geräte → Regler einstellen* können Admins einzelne
Reglerwerte verstellen (Heizkurve, Raum-Soll, Warmwasser-Soll,
Bivalenzpunkt, Betriebsart). Jede Verstellung braucht zwei Bestätigungen,
bleibt in engen Grenzen, landet im Änderungsprotokoll und lässt sich 24
Stunden lang mit einem Klick zurücknehmen. Erkannt werden diese Werte heute
für Stiebel-Eltron-Regler (WPM) über die ISG-Integration. Ein Test prüft den
Quelltext darauf, dass nur diese Stelle schreibt.

**Heizkurven-Assistent:** Aus den Raumabweichungen (Raumklima bzw.
Thermostate) schlägt die Integration je Heizkreis vor, ob er 0,5 K kühler
fahren kann, wärmer fahren muss – oder ob nur einzelne Räume am Heizkörper
scheitern (Engpass). Der Vorschlag wird nur vorausgefüllt; übernommen wird
erst nach der Rückfrage.

## Dashboard

Nach der Einrichtung legt die Integration das Dashboard **Heizungsanalyse**
selbst an (Seitenleiste) – acht Tabs, jeder beantwortet eine Frage und beginnt
mit einem Satz als Antwort. Keine Entity-Namen oder JSON von Hand, „?“-Erklärung
an jeder Kachel, hell und dunkel, auf Deutsch und Englisch.

| Tab | Frage |
|---|---|
| Übersicht | Läuft die Anlage so gut, wie sie bei diesem Wetter kann? |
| Effizienz | Wo geht COP verloren? |
| Betrieb | Wie läuft der Verdichter über den Tag? |
| Räume | Welcher Raum ist wann zu warm oder zu kalt? |
| Hydraulik | Wie fließt die Wärme gerade durchs Haus? |
| Änderungen | Hat eine Einstellung etwas gebracht? |
| Geräte | Was ist eingebaut, und fehlt etwas? Regler einstellen |
| System | Liefern alle Quellen, und was ist passiert? |

![Übersicht](docs/images/anlage.png)

| Hydraulik | Betrieb |
|---|---|
| ![Hydraulik](docs/images/hydraulik.png) | ![Betrieb](docs/images/betrieb.png) |
| **Räume** | **Effizienz** |
| ![Räume](docs/images/raeume.png) | ![Effizienz](docs/images/effizienz.png) |
| **Geräte** | **Handy, dunkel** |
| ![Geräte](docs/images/geraete.png) | ![Handy](docs/images/handy-dunkel.png) |

Bilder mit Beispieldaten. Details: [Dashboard](docs/dashboard.md).

## Status

Version 0.9.0b4 (Beta). Alle Analysestufen sind vorhanden: Repo-Gerüst (M0),
Einrichtung (M1), Kennzahlen (M2), Inventar und Dienste (M3), Raum- und
Kreisanalyse (M4), Findings (M5), Doku (M6), die dokumentierte Schnittstelle
zu raumklima-2 (M7), das selbst angelegte Dashboard (M8–M12) sowie
Protokoll, Diagnose und Debug-Spur (M13).
Veröffentlicht als `Goldi5/Heizungsanalyse`; CI mit ruff, pytest, hassfest,
HACS-Validierung und Dashboard-Tests (Node).

| Phase | Inhalt | Stand |
|---|---|---|
| M0 | Repo-Gerüst, CI, leere Integration | erledigt |
| M1 | Config-Flow, Entity-Mapping, Kreis- und Raum-Modell | erledigt |
| M2 | Kennzahlen (COP, Starts, Laufzeit, Vorlauf) | erledigt |
| M3 | Geräteinventar, Änderungsverlauf, Services | erledigt |
| M4 | Raum- und Kreisanalyse | erledigt |
| M5 | Findings-Engine | erledigt |
| M6 | Doku, Dashboard-Beispiel, Release 0.1.0 | erledigt |
| M7 | Zusammenspiel mit raumklima-2 | erledigt (Doku + Isolationstest) |
| | Release 0.1.1 auf GitHub | erledigt |
| M8 | Frontend-Bündel, Strategie, Ressource automatisch | erledigt (0.2.0) |
| M9 | Dashboard legt sich selbst an | erledigt (0.2.0) |
| M10 | Websocket `summary` – alle Daten in einem Aufruf | erledigt (0.2.0) |
| M11 | Ansichten: Anlage, Effizienz, Räume & Kreise, Vorher/Nachher, Inventar, Protokoll | erledigt (0.3.0) |
| M12 | „?“-Hilfe, Hell/Dunkel, DE/EN, Handy-Layout | erledigt (0.2.0) |
| M13 | Hydraulik: Spreizung, Wärmeleistung, COP jetzt, Puffer-Ladung, COP mit Warmwasser | erledigt (0.4.0) |
| M13 | Ereignisprotokoll, Diagnose, Debug-Spur, Reiter „Protokoll“ | erledigt (0.3.0) |
| M14 | Bedienung 0.7.0: Inventar und Einstellungen ohne JSON, Vergleichsformular, gemeinsame Bausteine | erledigt (0.7.0) |
| M15 | Datenkorrekturen: Aufheizzeit, F18 wetterbereinigt, entprellte Hinweise, Pufferanlagen, Raumklima-Räume, Kreis-Vorlauf, Warmwasserspeicher, Kosten und Wasser | Beta (0.7.1) |
| M16 | Neue Optik: acht Tabs mit Kernsatz, Fließbild, Betrieb, Geräte, Raum-Heatmap | Beta (0.8.0) |

## Voraussetzungen

- Home Assistant ab 2025.10 (siehe `hacs.json`).
- Recorder mit Langzeitstatistik für die gemappten Zähler (Standard).
- Quellen: WP-Strom (kWh), WP-Heizwärme (kWh), Außentemperatur,
  Verdichter-Status. Alles Weitere ist optional.

## Installation (HACS, benutzerdefiniertes Repository)

1. HACS öffnen, Integrationen, Drei-Punkte-Menü, *Benutzerdefinierte
   Repositories*.
2. URL dieses Repositories eintragen, Kategorie *Integration*.
3. Installieren und Home Assistant neu starten.
4. *Einstellungen, Geräte und Dienste, Integration hinzufügen,
   Heizungsanalyse*.

Ohne HACS: Ordner `custom_components/heizungsanalyse` nach
`config/custom_components/` kopieren und neu starten.

## Einrichtung

1. **Pflichtquellen** im Einrichtungsdialog wählen: Strom, Heizwärme,
   Außentemperatur, Verdichter-Status. Einheit, Geräteklasse und Verfügbarkeit
   werden geprüft; unpassende Entities werden abgelehnt.
2. **Optionen** (*Konfigurieren*): Ersatzstromquelle, Warmwasserwärme,
   Vorlauf/Soll-Vorlauf, Rücklauf, Puffer, Abtauung, Heizstab,
   Verdichterstarts und -laufzeit, Warmwasserspeicher (Ist, Soll, Ladepumpe,
   Zirkulationspumpe – trennt die Speicherverluste mit und ohne Zirkulation).
3. **Heizkreise** anlegen oder bearbeiten: Name, Typ, optional Ist- und
   Soll-Temperatur des Kreises, Pumpe, Mischer. Bei Stiebel Eltron wird das
   Soll zur Ist-Temperatur automatisch gefunden.
4. **Räume** anlegen oder bearbeiten: Name, Kreis, optional Climate-Entity und
   Ventilposition. Am besten das Klima-Entity von **Raumklima**: Es liefert
   den echten Raumfühler, das wirksame Soll und die Ventilöffnung; Räume im
   Beobachtungsmodus (Fußboden ohne Thermostat) zählen mit ihrer
   Komforttemperatur.
   Die Zuordnung Kreis zu Raum bestätigt immer der Nutzer; die Integration
   rät sie nie aus Entity-Namen. Räume ohne Regelung (Heizung dauerhaft aus)
   werden ohne Climate-Entity angelegt und lösen keine Raumhinweise aus.
5. **Wärmepumpe und Speicher** (*Konfigurieren*, optional): Modell aus dem
   Herstellerkatalog wählen. Dann vergleicht die Analyse mit dem Datenblatt:
   COP bei gleichem Wetter und Vorlauf (Prüfstand nach EN 14511), kleinste
   Leistungsstufe gegen den Wärmebedarf (ist Takten vermeidbar?), Abkühlung
   des Warmwasserspeichers ohne Zapfen. Bei Stiebel-Eltron-Reglern (WPM)
   zeigt *Geräte* zusätzlich die Heizkurve je Kreis aus Steilheit und
   Raum-Soll. Im Katalog: Stiebel Eltron WPL-A 05/07 HK 230 Premium,
   SBB 300-1 Plus, SBP 400 E – weitere Modelle gern per Issue mit Link zum
   Datenblatt.
6. **Schwellen** der Hinweise prüfen (*Konfigurieren, Schwellen der Hinweise*).
7. **Kosten und Wasser** brauchen keine eigene Einstellung: Strompreis
   (auch dynamisch) und Wasserzähler mit Preis kommen aus dem
   Energie-Dashboard von Home Assistant. Gerechnet wird Stunde für Stunde.

Die Zuordnung der Pflichtquellen lässt sich über *Neu konfigurieren*
ändern.

## Entities, Dienste, Hinweise

- [Entities](docs/entities.md): Sensoren, Attribute, Datenfenster.
- [Dienste](docs/services.md): Inventar pflegen, Zeiträume vergleichen,
  Bericht exportieren, neu berechnen.
- [Protokoll](docs/protokoll.md): Ereignisse, Diagnose, Debug-Spur, Datenschutz.
- [Hinweise](docs/findings.md)
- [Zusammenspiel mit raumklima-2](docs/raumklima-2.md): Regeln F01 bis F13, Schwellen, Grenzen.
- [Dashboard](docs/dashboard.md) – legt sich selbst an; ein YAML-Beispiel für
  eigene Karten bleibt in [dashboard-example.yaml](docs/dashboard-example.yaml).

## Grenzen

- Hinweise ersetzen keine Fachbetrieb-Beratung und keine
  Herstellerdokumentation.
- Ohne ausreichende Datenbasis gibt die Integration `unknown` aus statt zu
  schätzen. Fehlende Quellen erzeugen keine Kennzahl und kein Finding.
- Kennlinien (COP gegen Außentemperatur, Heizkurve) füllen sich erst über
  eine Heizperiode.
- Raum- und Kreiswerte sind Stichproben im Fünf-Minuten-Takt. Nach einem
  Neustart werden die letzten sieben Tage aus dem Verlauf von Home Assistant
  nachgetragen. Raumhinweise gibt es erst ab zwölf Stunden Daten.
- Raumhinweise lassen Zeiten mit offenem Fenster weg, ebenso Wärme, die nicht
  vom Heizkörper kommt. Einzelheiten in [Hinweise](docs/findings.md).
- An/Aus-Sensoren (Verdichter, Abtauung, Heizstab) haben keine
  Langzeitstatistik; sie werden aus dem Zustandsverlauf ausgewertet. Der reicht
  so weit zurück, wie der Recorder ihn aufbewahrt (Standard zehn Tage).
- Bei Anlagen mit Puffer laufen die Heizkreispumpen gewollt, während der
  Verdichter steht. Dort zeigt die Analyse den Laufanteil der Pumpe statt
  „Pumpe ohne Verdichter“, und Hinweis F03 entfällt.
- Livisi-Thermostate liefern keine Ventilposition. Raumkennzahlen nutzen dann
  nur Soll und Ist; ein hydraulischer Abgleich lässt sich damit nicht
  nachweisen.

## Datenschutz

Keine Klarnamen, UUIDs oder Standortdaten in Code, Tests, Fixtures oder
Diagnostics. Diagnostics enthält nur Zähler, Domänen und Kennzahlen; siehe
`custom_components/heizungsanalyse/diagnostics.py`.

## Entwicklung

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements_test.txt
.venv/bin/ruff check custom_components tests
.venv/bin/ruff format --check custom_components tests
.venv/bin/pytest tests -q -p no:logging

# Dashboard (Quelltext in frontend/src, gebaut nach www/heizungsanalyse-card.js)
cd frontend && npm ci && npm test && npm run build
```

CI führt zusätzlich `hassfest` und die HACS-Validierung aus
(`.github/workflows/validate.yml`). Beide brauchen das GitHub-Repo.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
