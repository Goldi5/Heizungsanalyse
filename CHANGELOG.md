## 0.9.0b4 – 2026-12-25 (Beta)

### Verbessert
- **Raumhinweise werten nur, wofür die Heizung etwas kann:**
  - Zeiten mit offenem Fenster zählen nicht mehr, ebenso das Aufheizen danach
    (höchstens 6 Stunden). Ein gelüfteter Raum gilt damit nicht als „zu kalt“.
  - Ein Raum, der warm ist, obwohl sein Heizkörper gar nicht heizt, wird nicht
    mehr als „zu warm“ gemeldet.
  - Beobachtungsräume aus Raumklima ohne eigene Komforttemperatur werden nicht
    bewertet.
- Der Heizkurven-Assistent rechnet mit denselben Werten.
- **Räume:** Die Kacheln nennen den Grund, wenn ein Raum nicht bewertet wird
  („meist gelüftet“, „warm ohne Heizung“, „kein Soll eingestellt“), und zeigen
  den Anteil der Lüftungszeit.

### Behoben
- Der Diagnose-Download brach mit einem Serverfehler ab.
- „Raum-Sollwert prüfen“ erscheint erst nach 12 Stunden Messwerten.

## 0.9.0b3 – 2026-11-21 (Beta)

### Neu: Heizkurven-Assistent
- **Geräte → Regler einstellen** zeigt je Heizkreis einen Vorschlag, der aus
  den Raumabweichungen der letzten Tage abgeleitet ist (Raumklima bzw.
  Thermostate):
  - **kühler möglich:** alle Räume halten ihr Ziel und liegen im Mittel
    mindestens 0,3 K darüber → Raum-Soll 0,5 K tiefer.
  - **wärmer nötig:** die Mehrheit der Räume bleibt oft (über 15 % der Zeit)
    unter dem Ziel → Raum-Soll 0,5 K höher.
  - **Engpass:** nur einzelne Räume bleiben zurück → das liegt am Heizkörper
    oder an der Voreinstellung; die Kurve bleibt, die Räume werden genannt.
- „Vorschlag eintragen“ füllt die Werte nur vor – übernommen wird wie bisher
  erst nach der Rückfrage, und 24 Stunden lang lässt sich alles zurücknehmen.
- Die Übersicht nennt „kühler möglich“ / „wärmer nötig“ unter „Was ist zu tun“.
- Nur Räume mit genug Messwerten (gut 1,5 Tage) zählen.

## 0.9.0b2 – 2026-11-21 (Beta)

### Neu
- **Regler einstellen:** Jede Verstellung zeigt, ob der Regler den Wert
  übernommen hat („übernommen“, „wartet auf Regler“, „nicht übernommen“).
- **Änderungen von außen:** Verstellt jemand Heizkurve, Sollwerte,
  Bivalenzpunkt oder Betriebsart am Regler, in der ISG oder über ein anderes
  System, landet das automatisch unter „Änderungen“ – mit altem und neuem
  Wert.

### Behoben
- Frost-Vorschau: Vorhersagetage mit Mitternacht in UTC wurden dem Vortag
  zugeordnet; vergangene Tage erscheinen nicht mehr.

## 0.9.0b1 – 2026-11-21 (Beta)

### Neu: Regler einstellen
- **Geräte → Regler einstellen:** Heizkurve (Steilheit), Raum-Soll Tag und
  Absenkung je Heizkreis, Warmwasser-Soll Komfort und Eco,
  Bivalenztemperatur Heizen und Warmwasser, Betriebsart – direkt aus dem
  Dashboard. Heute für Stiebel Eltron WPM über die ISG-Integration.
- **Doppelte Bestätigung:** Wert mit − / + wählen, „Übernehmen…“, dann
  „Ja, ändern“. Erst dann geht der Wert an den Regler.
- **Vorschau:** Bei Heizkurve und Raum-Soll zeigt die Karte sofort den neuen
  Vorlauf bei +7, 0 und −7 °C.
- **Sichere Grenzen**, enger als der Regler: Steilheit 0,1–1,5, Raum-Soll
  16–25 °C, Warmwasser 40–60 °C, Bivalenz −20 bis +5 °C.
- **Nur Admins** können ändern; alle anderen sehen die Werte.
- **Protokoll und Rückgängig:** Jede Verstellung landet unter „Änderungen“
  (Vorher-Nachher-Vergleich) und lässt sich 24 Stunden lang mit einem Klick
  zurücknehmen – auch nur, wenn der Wert seitdem nicht anders verstellt wurde.

### Neu: Zeitprogramm-Check
- Läuft die Zirkulation in mindestens 3 der letzten 7 Nächte zwischen 0 und
  4 Uhr, erscheint ein Hinweis in der Übersicht und im Betrieb („Zeitprogramm
  oder Uhrzeit am Regler prüfen“). Dasselbe als Info für nächtliches
  Warmwasserladen.

### Neu: Frost-Vorschau
- **Übersicht → Nächste Tage:** Wärmebedarf im Tagesmittel und in der
  kältesten Stunde aus den eigenen Messtagen, gegen die größte Leistung der
  Wärmepumpe laut Datenblatt – „reicht“, „knapp“ oder „zu wenig“.
- Hinweis, wenn der Heizstab bei der Vorhersage noch gesperrt wäre
  (Bivalenztemperatur unter der Tiefsttemperatur).
- Neue Option *Wettervorhersage* unter *Konfigurieren → Wärmepumpe und
  Speicher*.

## 0.8.0b4 – 2026-11-20 (Beta)

### Behoben
- Nach dem Speichern der Optionen zeigte das Dashboard bis zu fünf Minuten
  „noch nicht eingerichtet“, weil die kurze Antwort während des Neuladens
  zwischengespeichert wurde. Jetzt fragt die Karte nach 15 Sekunden erneut.

## 0.8.0b3 – 2026-11-20 (Beta)

### Neu: Zirkulation
- Neue optionale Quelle **Zirkulationspumpe Warmwasser** (Status) unter
  *Konfigurieren → Optionale Quellen*.
- **Hydraulik:** Zirkulationsring vom Speicher durchs Haus zurück, mit Pumpe
  und Live-Zustand.
- **Betrieb:** eigene Spur „Zirkulation“ im Zeitstreifen.
- **Warmwasserspeicher:** Abkühlung getrennt mit und ohne laufende
  Zirkulation, Laufzeit der Zirkulation in Stunden pro Tag; der Vergleich mit
  dem Datenblatt nutzt den Wert ohne Zirkulation.
- **Geräte:** Zirkulationspumpe in der Pumpenliste.

## 0.8.0b2 – 2026-11-20 (Beta)

### Neu: Herstellerdaten
- **Wärmepumpe und Speicher wählen** (*Konfigurieren → Wärmepumpe und
  Speicher*). Katalog mit Datenblattwerten: Stiebel Eltron WPL-A 05/07 HK 230
  Premium, SBB 300-1 Plus, SBP 400 E.
- **Übersicht:** zweite Linie im Kennlinien-Diagramm – COP laut Datenblatt bei
  Außentemperatur und Vorlauf des jeweiligen Tages – und der Anteil, den die
  Anlage davon erreicht (80–95 % sind im Betrieb gut, weil der Prüfstand
  weder Abtauen noch Pumpen kennt).
- **Starts/Tag:** zeigt den mittleren Wärmebedarf neben der kleinsten
  Leistungsstufe der Wärmepumpe. Liegt der Bedarf darunter, ist Takten
  physikalisch nicht zu vermeiden.
- **Geräte:** Datenblatt der Wärmepumpe (SCOP, COP-Punkte, Leistungsbereich,
  Einsatzgrenzen, Mindest-Volumenstrom, Kältemittel), Speicher mit Inhalt und
  Wärme je Kelvin, **Heizkurven laut Regler** (Stiebel WPM: Steilheit und
  Raum-Soll je Kreis, Regler-Soll gegen Kurve, Hinweis auf fehlende Absenkung).
- **Warmwasserspeicher:** erwartete Abkühlung ohne Zapfen aus dem
  Bereitschaftsverlust des Datenblatts neben der gemessenen.

## 0.8.0b1 – 2026-11-20 (Beta)

### Neue Optik
- **Acht Tabs, jeder mit einer Frage und einem Satz als Antwort:** Übersicht,
  Effizienz, Betrieb (neu), Räume, Hydraulik, Änderungen, Geräte, System.
  Navigation mit Symbolen, auf dem Handy in einer Zeile wischbar.
- **Übersicht:** Kernsatz („läuft so effizient, wie es bei 6 °C zu erwarten
  ist“), Kennlinie mit Erwartungsband, „Was ist zu tun“, Live-Werte, vier
  Kennzahlen mit einheitlicher Farblogik, Kostenleiste.
- **Betrieb (neu):** Zeitstreifen der letzten 7 Tage je Tag (Verdichter,
  Warmwasser, Abtauen, Heizstab), Laufzeit je Start als Histogramm, Starts
  nach Außentemperatur, Spreizung und Puffer-Ladung mit Zielband,
  Warmwasserspeicher.
- **Räume:** Heatmap Raum × Uhrzeit (Abweichung zum Soll, 7 Tage),
  Raumkarten mit Ventilöffnung, gelernter Aufheizzeit aus Raumklima,
  Thermostat-Modell und Batterie.
- **Hydraulik:** animiertes Fließbild mit Live-Werten – Wärmepumpe,
  Umschaltung Heizen/Warmwasser, Puffer, Warmwasserspeicher mit Zapfung,
  Heizkreise mit Ist/Soll und Raum-Chips. Rohrfarbe = Temperatur, Bewegung nur
  bei laufender Pumpe.
- **Geräte:** Wärmepumpe, Pumpen und Thermostate automatisch aus dem
  Geräteregister und aus Raumklima; das Inventar ergänzt nur noch, was Home
  Assistant nicht weiß.
- Einheitliche Diagramme mit Zielbändern statt Schwellenlinien.

### Geändert
- Der Tab **Einstellungen** entfällt. Eingerichtet wird nur noch unter
  Einstellungen → Geräte & Dienste → Heizungsanalyse → Konfigurieren.
- Heizkreise vom Typ **Puffer** gelten als Teil des Puffers: kein
  Soll-Vergleich, im Fließbild am Puffer.
- Raumklima-Räume im Beobachtungsmodus (Fußboden ohne Thermostat) lassen sich
  unter Konfigurieren zuordnen.

## 0.7.1b1 – 2026-11-19 (Beta)

### Behoben
- **Aufheizzeit stand überall auf 5 Minuten.** Gezählt wurde jede kleine
  Soll-Anhebung, auch wenn der Raum schon warm war (z. B. Vorheizen um 0,5 K).
  Jetzt zählt eine Aufheizung nur, wenn der Raum mindestens 1 K unter dem
  neuen Soll lag, und angezeigt wird der Median erst ab drei Fällen.
- **F18 „COP-Einbruch“ schlug bei jeder Kältewelle an.** Verglichen wird jetzt
  mit dem COP, den die eigene Kennlinie bei der tatsächlichen
  Außentemperatur erwarten lässt (gerechnet aus den Tagen davor), nicht mit
  dem 30-Tage-Wert.
- **Protokoll voller „Neuer Hinweis F05“.** Jede Wertänderung eines aktiven
  Hinweises wurde als neuer Hinweis eingetragen, und ein Raum, der um die
  Schwelle pendelt, erzeugte alle fünf Minuten zwei Einträge. Hinweise sind
  jetzt entprellt: neu beim ersten Auftreten, erledigt erst nach zwei Stunden
  Abwesenheit, dazwischen nur ein Eintrag beim Wechsel Hinweis ↔ Warnung.
- **„Pumpe ohne Verdichter“ bei Pufferanlagen.** Hinter einem Puffer ist das
  gewollt; der Wert war nur der Anteil Verdichter-aus. Bei Pufferanlagen
  entfällt F03, angezeigt wird der Laufanteil der Pumpe.
- **Quellen-Check zeigte 0/0 Zeilen.** Der Status-Befehl hatte feste Nullen,
  die Diagnose vertauschte Schlüssel und Entity. Beide nutzen jetzt dieselbe
  echte Prüfung.
- „dhw_operation_entity“ stand als Rohname in der Quellenliste.

### Neu
- **Raumklima-Räume** als Quelle: echter Raumfühler statt Thermostat-Fühler,
  wirksames Soll, Ventilöffnung. Räume im Beobachtungsmodus (Fußboden ohne
  Thermostat) zählen mit ihrer Komforttemperatur.
- **Vorlauf je Heizkreis**: Ist gegen Soll, live und als Median über 7 Tage.
  Neues Feld „Soll-Temperatur des Kreises“; bei Stiebel Eltron wird es zur
  Ist-Temperatur automatisch gefunden.
- **Warmwasserspeicher**: Ist, Soll, Ladepumpe, Ladungen pro Tag, Ladedauer
  und Abkühlung in K/h (neue optionale Quellen).
- **Kosten und Wasser** aus dem Energie-Dashboard: Strom Heizen und
  Warmwasser Stunde für Stunde mit dem jeweils gültigen Preis (auch
  dynamisch), Wärmepreis in ct/kWh, Wasserverbrauch und -kosten. Lesefehler
  des Wasserzählers werden übersprungen.
- **Konfigurieren** kann Heizkreise und Räume jetzt auch bearbeiten, nicht
  nur hinzufügen und entfernen.

## 0.7.0b5 – 2026-11-18

### Neu
- **Katalog deutlich erweitert** (22 Pumpen, 6 Thermostatventile): Grundfos
  ALPHA2 und ALPHA3 (15-40 bis 32-60), MAGNA3 32-60 und 40-80, Wilo Yonos PICO
  25/1-4 und 25/1-6, Danfoss RA-N 10/15/20/25, Oventrop AV 6 und AV 9.
- **Korrektur Oventrop AV 6**: Die bisher hinterlegten kv-Werte gehörten zur
  Baureihe F. Jetzt stehen die AV-6-Werte bei 2 K P-Abweichung im Katalog.
- Jeder Eintrag nennt Quelle und Datenblattbezug; die Werte sind
  Maximalwerte, keine Auslegung.

## 0.7.0b4 – 2026-11-18

### Neu
- **Herstellerkatalog für das Inventar**: gängige Pumpen (Grundfos ALPHA2
  25-40, Wilo Yonos PICO 25/1-4 und 25/1-6) und Thermostatventile (Danfoss
  RA-N 10/15/20, Oventrop AV 6) lassen sich als Auswahl anlegen. Das Formular
  wird mit den Datenblattwerten (Hersteller, Modell, Regelart, Leistung,
  Förderstrom, Förderhöhe, Voreinstellungen) vorbelegt, die Quelle steht am
  Feld. Freitext bleibt möglich; die Werte sind Maximalwerte und keine
  Auslegung der Anlage.
- **Neue Pumpenfelder** `flow_m3h` (max. Förderstrom) und `max_head_m`
  (max. Förderhöhe) im Inventar und in der Vollständigkeitsanzeige.
- Neuer WebSocket-Befehl `heizungsanalyse/inventory/catalog`.

## 0.7.0b3 – 2026-11-18

### Neu
- **Inventar ohne JSON**: Felder kommen aus dem Backend-Schema
  (`heizungsanalyse/inventory/schema`), Schlüssel werden aus Heizkreis oder
  Raum abgeleitet. Tabelle mit Bearbeiten/Löschen, Vorbelegung, Grund-Feld,
  Vollständigkeitsanzeige, „Aus Räumen übernehmen“ und Link zum Vergleich.
- **CSV-Austausch** für das Inventar (Export und Import mit Zeilen- und
  Feldfehlern) statt handgeschriebenem JSON.
- **Einstellungen ohne JSON**: Quellen mit Entity-Feldern, Heizkreise und
  Räume als Listen, Schwellen mit Einheit/Grenzen und Zurücksetzen.
  `config/save` liefert feldbezogene Fehler; unveränderte Werte blockieren
  das Speichern nicht.
- **Vorher/Nachher-Formular**: „Was“ und „Einstellung“ als Auswahl aus
  Inventar und Heizkurve, alter Wert vorbelegt.
- **Vorabprüfung im Browser**: Pflichtfelder, unbekannte Entities, Einheiten,
  doppelte Kennungen und Schwellenbereiche werden vor dem Speichern geprüft;
  die Fehler stehen direkt am Feld. „Aus Räumen übernehmen“ fragt vorher nach.
- **Vollständigkeitshinweise**: Jeder unvollständige Inventarbereich erklärt,
  wofür die fehlenden Angaben gebraucht werden.
- **Screenshots** aller acht Tabs in hell/dunkel und Desktop/Mobile unter
  `docs/screenshots/0.7.0/`.
- Neuer Dienst `remove_inventory_item`.
- `docs/design.md` mit Bestandsaufnahme und Gestaltungsregeln.

### Geändert
- Gemeinsame Bausteine (`components.js`): Kacheln, Formularfelder, Tabellen,
  Hinweise und Fortschritt; einheitliche Abstände und Typografie.
- Tabellen werden auf schmalen Bildschirmen zu Karten; Bedienelemente
  mindestens 44 px hoch; Navigation bricht auf Mobil um statt seitlich zu
  scrollen. Akzentfarben an `raumklima-2` angeglichen.
- Umlaute in sichtbaren Texten korrigiert (u. a. „Räume“, „lädt“,
  „Wärmepumpe“).

### Behoben
- `radiators` fehlte im leeren Inventar und wurde beim Laden nicht ergänzt.

## 0.7.0b2 – 2026-11-17 (Beta)

### Behoben
- **Navigation**: `hass.navigate` existiert im Karten-Kontext nicht – Wechsel
  jetzt über `history.pushState` + `location-changed`.
- **Protokoll**: Statusdaten über neuen `heizungsanalyse/status`-WS (kein
  Admin nötig); Diagnose bleibt Admin-Download.
- **Inventar**: Bereich `radiators` ergänzt.

### Neu
- **Inventar-Editor** im Inventar-Tab: Einträge für Pumpen, Thermostate,
  Hydraulik und Heizkörper direkt im Dashboard anlegen (JSON-Werte).

## 0.7.0b0 – 2026-11-17 (Beta)

### Neu
- **Dashboard-Navigation**: In-Card-Navigationsleiste mit Pills für alle
  Ansichten (Anlage, Effizienz, Räume, Vorher/Nachher, Inventar, Protokoll,
  Einstellungen, Schema); Wechsel ohne Umweg über HA-Tabs.
- **Loading-Skeleton** und einheitliche Navigation auf allen Ansichten.
- **Live-Refresh** auf allen Views (bisher nur Räume).

### Geändert
- Navigations-Pills, Skeleton-Animation, Mobile-Overflow-Scroll.

## 0.6.1 – 2026-11-17

### Neu
- **Heizkurvenvorschlag in den Einstellungen**: Median-Abweichung je
  Außentemperatur-Bin, geschätzter COP-Gewinn, Konfidenz, manuelle
  Anpassung von Offset und Steigung.
- **Dashboard-Upgrade (M21)**: Hero-Banner, Alert-Karten, größere KPIs,
  verbesserte Sparklines und Dark-Mode-Polish.

## 0.6.0 – 2026-11-17

### Neu
- **Heizkurvenvorschlag** (Service `suggest_heating_curve`, Finding F16):
  Offset/Steigung aus Vorlauf-Abweichung, geschätzter COP-Gewinn, Konfidenz.
- **Wunschtemperaturen** (Finding F17): Plausibilitätsprüfung pro Raum.
- **Fehleranalyse Live** (Findings F18 COP-Einbruch, F19 Vorlauf-Spitzen).
- **Jahresauswertung**: Heizgradtage, wetterbereinigter Jahres-COP, Kosten
  und CO₂ (Preis/CO₂-Faktor über Optionen), automatische Bewertung von
  Änderungen nach 7 Tagen (Verdict im Speicher + Protokoll).
- **Alerts**: Event `heizungsanalyse_alert` bei neuen Warnungen.
- **Einstellungsseite** und **Anlagenschema** im Dashboard (0.5.0).

## 0.5.0 – 2026-11-17

### Neu
- **Einstellungsseite** im Dashboard (Ansicht „Einstellungen“): Pflicht- und
  optionale Quellen, Heizkreise, Räume und Schwellen direkt im Browser
  ändern; Speichern lädt die Integration neu. Websocket `heizungsanalyse/config`
  (lesen) und `heizungsanalyse/config/save` (Admin).
- **Anlagenschema** (Ansicht „Schema“): Fließbild Wärmepumpe → Puffer →
  Heizkreise → Räume mit Live-Werten (COP, Vorlauf, Pumpenleerlauf,
  Ist/Soll, Abweichung).
- **Anlagenblatt** als Service `heizungsanalyse.export_plant_sheet`: Markdown
  mit Aufbau, Einstellungen, Kennzahlen, Inventar und Hinweisen – druckbar.
- **Hydraulischer Abgleich**: Inventar-Bereich `radiators` (Ventilpreset,
  Soll-/Ist-Durchfluss, Spreizung), Finding F15 (Rücklauftemperatur zu hoch),
  Schwelle `return_temp_max_c`.
- **Warmwasserbetrieb** als optionale Quelle (`dhw_operation_entity`): Stunden
  mit Warmwasser-Ladung werden aus Vorlauf-Abweichung und Puffer-Ladung
  herausgerechnet.
- **Aufheizzeit** korrigiert (keine 0-minütigen Scheinwerte nach Backfill).

### Aufräumen
- Veraltete Tags/Releases `v0.1.0`, `v0.2.0`, `v0.2.1` entfernt.

## 0.4.1 – 2026-11-17

### Neu
- **Warmwasserbetrieb als optionale Quelle** (`dhw_operation_entity`): binärer
  Sensor, der anzeigt, wann die Wärmepumpe Warmwasser lädt. Die Stunden mit
  Warmwasser-Ladung werden aus der Puffer-Ladung (Overshoot) und aus der
  Vorlauf-Abweichung herausgerechnet, damit die 50-°C-Ladung den Puffer nicht
  verfälscht.
- **Aufheizzeit korrigiert**: Scheinbare 0-minütige Aufheizungen aus dem
  nachgetragenen Verlauf werden nicht mehr als Messwert gezählt.

### Behoben
- `heating_up_times` ignoriert Aufheizversuche mit 0 Minuten Dauer (Rechen-
  fehler nach Neustart/Backfill).

## 0.4.0 – 2026-11-17

### Neu
- **Neue optionale Quellen** (Konfigurieren → Optionale Quellen):
  WP-Vorlauf, Volumenstrom, Leistung jetzt (W/kW), Warmwasser-Strom (kWh) und
  ein zweiter Laufzeit-Zähler. „Rücklauftemperatur“ ist jetzt ausdrücklich der
  Rücklauf der Wärmepumpe.
- **Spreizung** (WP-Vorlauf − WP-Rücklauf, nur Stunden mit laufendem
  Verdichter): Median, Tagesverlauf und Hinweis **F14**, wenn sie dauerhaft
  unter 3 K (Volumenstrom hoch, Pumpe prüfen) oder über 8 K liegt. Beide
  Grenzen sind einstellbar.
- **„Jetzt“-Kachel** in der Ansicht Anlage: Wärmeleistung aus Volumenstrom ×
  Spreizung, Stromaufnahme, COP jetzt und Spreizung, dazu „Verdichter läuft/aus“.
- **Puffer-Ladung**: wie weit der WP-Vorlauf über dem Puffer-Soll lädt
  (Tagesverlauf, Median) – getrennt von der Regelgüte des Puffers (F01).
- **COP inklusive Warmwasser** unter dem COP der letzten 7 Tage, sobald
  Warmwasser-Wärme und -Strom zugeordnet sind. Damit vergleicht F13 einen
  Gesamtzähler (z. B. Netzmessung) als Ersatzquelle mit Heiz- plus
  Warmwasser-Strom statt nur mit dem Heizstrom.
- **Zwei Laufzeit-Zähler** (z. B. Heizung und Warmwasser) werden addiert.
- Anlagen-Check: Spreizung als elfte Prüfung.

### Behoben
- Quellen-Check meldete die Stromzähler als „unpassend“ (erwartete W/kW statt
  kWh) und An/Aus-Sensoren als „keine Statistik“. Jetzt: Zähler = Energie,
  An/Aus-Sensoren „aus Verlauf“.

## 0.3.3 – 2026-11-17

### Behoben
- **Vorlauf Ist − Soll blieb leer**, wenn der Verdichter ein An/Aus-Sensor ist:
  Die Auswertung verlangte „Verdichter lief“, fand dafür aber keine Statistik
  und verwarf jede Stunde. Jetzt kommt der Laufanteil je Stunde aus dem
  Zustandsverlauf; ohne jede Verdichterinformation wird über alle Stunden
  gerechnet (wie dokumentiert).
- **Raumwarnung nach einer einzigen Messung:** Räume werden erst ab zwölf
  Stunden Stichproben bewertet.

### Neu
- **An/Aus-Sensoren aus dem Zustandsverlauf:** Abtauung und Heizstab (Stunden
  pro Tag), Verdichterlaufzeit je Zyklus und – ohne Startzähler – Starts pro
  Tag werden aus dem Verlauf berechnet (`analysis/onoff.py`, alle 30 min).
- **Kein leeres Fenster nach dem Neustart:** Raum-, Pumpen- und
  Mischerstichproben der letzten sieben Tage werden aus dem Verlauf
  nachgetragen (Protokoll: „Verlauf nachgetragen“).
- **Ehrlicher Anlagen-Check:** Er zeigt „x von 10 Prüfungen aktiv“ und listet,
  was fehlt (kein Sensor / noch keine Daten). Laufen COP oder Vorlauf-Prüfung
  nicht oder weniger als 70 % der Prüfungen, heißt die Stufe „Eingeschränkt“
  statt „Gut“/„Sehr gut“.

### Geändert
- Schwellen kalibriert: Vorlauf über Soll ab **2 K** (vorher 5 K), Starts ab
  **12 pro Tag** (vorher 20). Eigene Werte im Optionsdialog bleiben erhalten.

## 0.3.2 – 2026-11-17

### Behoben
- **Start nach dem Update von 0.2.x schlug fehl** („Fehler beim Einrichten“,
  alle Sensoren nicht verfügbar): 0.3.0 hat die Speicherversion erhöht, aber
  keine Übernahme der alten Daten mitgeliefert. Home Assistant brach dann mit
  `NotImplementedError` ab. Alte Daten (Inventar, Änderungen, Roll-ups) werden
  jetzt unverändert übernommen, neue Bereiche ergänzt.

## 0.3.1 – 2026-11-17

### Behoben
- **Dashboard wurde nicht angelegt:** Home Assistant verlangt einen Bindestrich
  im Pfad eines Dashboards; `heizungsanalyse` wurde stillschweigend abgelehnt.
  Der Pfad ist jetzt `heizungs-analyse`. Scheitert das Anlegen trotzdem, steht
  der Grund im Protokoll.
- **Fehlte in „Dashboard hinzufügen“:** Die Strategie meldet sich jetzt wie bei
  Raumklima als Vorlage „Heizungsanalyse“ an und lässt sich dort auswählen.
- Das „?“ an „Laufzeit / Zyklus“ zeigte den Hilfetext des Systemstatus
  (doppelter Schlüssel); doppelte Übersetzungen entfernt.

## 0.3.0 – 2026-11-17

### Neu
- **Ereignisprotokoll** (`event_log.py`): höchstens 2000 Einträge oder 30 Tage,
  verzögert im eigenen Speicher (Feld `log`). Kategorien: Start (mit Marker
  „— Neustart —“), Auswertung (Dauer, Statistikzeilen, Tage – gedrosselt auf
  jede Änderung oder jeden 12. Lauf), Quelle, Hinweis, Konfiguration, Inventar,
  Dashboard, Karte und Fehler.
- **Diagnose** (`diagnostics.py`): Versionen, Konfiguration mit Entity-IDs,
  Quellen-Check mit Ampel und Handlungstipp, Kennzahlen und Summary, Tageswerte
  (31), COP-/Kurven-Bins, Vorlauf-Stunden, Hinweise mit Beleg, Raum- und
  Kreisliste mit Stichproben und Verwerfungsgründen, Speicher, Laufzeit,
  Protokoll (48 h) und Debug-Spur (12 h). Als Download und über
  `heizungsanalyse/diagnostics` (nur Admin), geschwärzt.
- **Debug-Spur** (`debug_log.py`): eigener Logging-Handler auf die Integration,
  3000 Zeilen / 12 Stunden, beim Start geladen, beim Stoppen gesichert.
- **Sechster Reiter „Protokoll“** in der Dashboard-Strategie: Systemstatus
  (Backend/Karte, letzter und nächster Lauf, Fehler, Speicherstand),
  Quellen-Check als Tabelle, Protokoll mit Kategorie-/Stufen-Chips, Suche,
  Zeitraum (24 h / 7 / 30 Tage), nach Tag gruppiert, aufklappbaren Details,
  Neustart-Trennlinien, Aktualisierung alle 30 Sekunden. Werkzeuge:
  Diagnose herunterladen, Protokoll kopieren, „Jetzt neu berechnen“.
- **Websocket:** `heizungsanalyse/log` (Filter `since`, `level`, `cat`, `q`,
  `limit`; neueste zuerst), `heizungsanalyse/diagnostics` (Admin),
  `heizungsanalyse/trace` (Kartenfehler, max. 20/min).
- **Dienst `heizungsanalyse.refresh`** – Coordinator neu rechnen, rein lesend.
- Karte meldet Lade- und Darstellungsfehler selbst über `heizungsanalyse/trace`.

### Doku
- Neu: [docs/protokoll.md](docs/protokoll.md) – Inhalt, Aufbewahrung,
  Diagnose, Datenschutz. README, Dashboard- und Dienste-Doku ergänzt.

## 0.2.1 – 2026-11-17

### Behoben
- **Keine Kennzahlen trotz vorhandener Statistik:** Aktuelle Home-Assistant-
  Versionen liefern den Beginn einer Statistikzeile als Zeitstempel statt als
  Datum. Diese Zeilen wurden verworfen – COP, Starts, Vorlauf-Abweichung und
  „Tage mit Daten“ blieben leer, und F12 meldete fälschlich fehlende
  Langzeitstatistik. Beide Formate werden jetzt gelesen.
- **Abgeschaltete Räume lösen keine Hinweise mehr aus:** Ein Soll unter 10 °C
  (Frostschutz, bewusst aus) zählt nicht als Komfortziel. Vorher meldete F05
  z. B. „9,9 K über dem Soll“ für einen Raum auf 6 °C.
- Bezeichner aus Namen mit „ß“ werden mit „ss“ gebildet (Fußboden →
  `fussboden`).

## 0.2.0 – 2026-11-17

### Neu
- **Dashboard, das sich selbst anlegt:** Nach der Einrichtung erscheint
  „Heizungsanalyse“ in der Seitenleiste – einmalig, nur für Admins angelegt,
  ein vorhandenes Dashboard wird nie überschrieben. Die Kartendatei trägt sich
  selbst als Lovelace-Ressource ein (YAML-Modus: Extra-Modul).
- **Fünf Ansichten** aus einer Dashboard-Strategie (`custom:heizungsanalyse`),
  ohne Entity-Namen von Hand:
  - *Anlage*: Anlagen-Check (0–100), COP 7/30 Tage, Starts pro Tag, Laufzeit
    je Zyklus, Vorlauf Ist − Soll – jeweils mit 30-Tage-Verlauf –, Hinweise
    mit Beleg, COP-Kennlinie über der Außentemperatur, Energie, „Was fehlt?“.
  - *Effizienz*: COP-Verlauf mit Außentemperatur und Änderungsmarken,
    Heizkurve (Ist/Soll-Vorlauf), Takten nach Außentemperatur, Laufzeit je
    Zyklus, Abtauen & Heizstab, Warmwasseranteil, Energie (30/90/365 Tage).
  - *Räume & Kreise*: Abweichung zum Soll je Raum mit Toleranzband und p90,
    Zeitanteile zu kalt/zu warm, Aufheizzeit, Live-Ist/Soll; Pumpe ohne
    Verdichter und Mischer-Impulse je Kreis.
  - *Vorher / Nachher*: Änderungen mit 7 Tagen davor/danach, wetterbereinigter
    COP-Effekt über die eigene Kennlinie, Änderung direkt eintragen.
  - *Inventar*: Pumpen, Thermostate, Hydraulik, Datenquellen, Bericht als
    Markdown herunterladen.
- „?“ an jeder Kachel mit Erklärung, Hell/Dunkel, Deutsch/Englisch,
  Handy-Layout; Diagramme zeichnen sich in der echten Breite (Schrift bleibt
  überall gleich groß).
- Websocket `heizungsanalyse/summary`: alle Dashboard-Daten in einem Aufruf
  (rein lesend), dazu `dashboard/status` und `dashboard/mark`.

### Geändert
- Texte durchgehend mit Umlauten (Hinweise, Einrichtung, Dienste, Doku).
- Kommazahlen in deutschen Hinweistexten mit Komma.

### Entfernt
- Versehentlich eingecheckte Datei `.local/state/gh/device-id` (jetzt in
  `.gitignore`).

## 0.1.1 – 2026-11-17

### Neu
- **Zusammenspiel mit raumklima-2** (`docs/raumklima-2.md`): Schnittstelle,
  Regeln gegen Doppelungen, was raumklima-2 lesen kann, empfohlene Aufteilung.
- **Isolationstest** (`tests/test_isolation.py`): keine raumklima-Importe, keine
  fest verdrahteten Entity-IDs, eigene Domain.
- README um das Zusammenspiel und die Dokumentationsliste ergänzt.
- Brand-Icon (`brand/icon.png`) für HACS und Repo-Themen.

### Behoben
- `CONFIG_SCHEMA` ergänzt (hassfest-Warnung).
- Überzähliger `options.init`-Block in den Übersetzungen entfernt und
  Beschreibung für den Optionsdialog ergänzt (hassfest-Fehler).

### Veröffentlichung
- Erstes öffentliches Repo `Goldi5/Heizungsanalyse`; CI (ruff, pytest,
  hassfest, HACS) grün.

## 0.1.0 – 2026-11-17

Erste Fassung für HACS (benutzerdefiniertes Repository). Die Zwischenstände
0.1.0b0 bis 0.7.0b0 waren Phasenmarker während der Umsetzung.

### Enthalten
- Einrichtung über die UI mit Pflichtquellen, optionalen Quellen, Heizkreisen,
  Räumen und Schwellen.
- Kennzahlen aus der Recorder-Statistik: COP (7/30 Tage), Starts pro Tag,
  Laufzeit je Zyklus, Vorlauf-Abweichung, Tage mit Daten.
- Geräteinventar mit Änderungsverlauf und Roll-ups; Dienste
  `update_inventory`, `log_change`, `compare_periods`, `export_report`.
- Raum- und Kreisanalyse aus Stichproben, inklusive Räumen ohne Ventilposition.
- Findings F01 bis F13 mit konfigurierbaren Schwellen, Sensor und Ereignis.
- Anonymisierte Diagnostics, Dokumentation und Dashboard-Beispiel.

### Bekannte Grenzen
- Raum- und Kreiswerte sind stichprobenbasiert und beginnen nach einem Neustart
  neu.
- Schwellen sind Platzhalter und mit realen Daten zu kalibrieren.
- Livisi-Thermostate liefern keine Ventilposition.

## 0.7.0b0 – 2026-11-17

### Neu
- **Diagnostics** (`diagnostics.py`): Version, Quell-Domänen, Zähler,
  Kennzahlen, Schwellen und Finding-IDs. Ohne Entity-IDs, Raumnamen oder
  Standortdaten.
- **Dokumentation:** `docs/entities.md` mit allen Sensoren, Attributen und
  Datenfenstern; `docs/dashboard-example.yaml` mit Anlagen-, Raum-, Kreis- und
  Inventaransicht.
- **README:** Installation, Einrichtungsschritte, Grenzen und Datenschutz
  ausgebaut.

### Offen
- GitHub-Release `v0.1.0` und HACS-Validierung brauchen ein Remote.

## 0.6.0b0 – 2026-11-17

### Neu
- **Findings-Engine** (`analysis/findings.py`) mit F01 bis F13: Vorlauf,
  Taktung, Pumpen-Leerlauf, Raum-Abweichung, Heizstab, Doppelsensoren,
  verfügbare Pflichtquellen, Abtauung, COP-Kennlinie, Mischer, fehlende
  Statistik und Stromquellen-Vergleich.
- **Konfigurierbare Schwellen** im Optionsdialog (zehn Werte, Standard aus dem
  Arbeitsauftrag), gespeichert unter `options.thresholds`.
- **Sensor `findings`** mit Anzahl, Schwere-Zählern, Details und Schwellen als
  Attribute; Ereignis `heizungsanalyse_findings` bei Änderung.
- **Zweisprachige Hinweistexte** (`findings_text.py`, de/en) mit Beleg und
  Empfehlung, ohne Handlungsanweisung an die Anlage.
- **Tests:** je Regel mindestens ein positiver und ein negativer Fall, Schwellen,
  Sortierung, Ereignis und Sprache.

### Dokumentation
- `docs/findings.md` mit Regeltabelle, Schwellen und Grenzen; `docs/services.md`
  um das Findings-Ereignis ergänzt.

## 0.5.0b0 – 2026-11-17

### Neu
- **Raumkennzahlen** (`analysis/rooms.py`): Median und P90 der Abweichung
  Ist minus Soll, Zeitanteile unter/über 1 K, Aufheizzeit nach
  Sollwert-Anhebung per Flankenerkennung, Rangliste kalt zuerst.
- **Kreiskennzahlen** (`analysis/circuits.py`): Pumpen-Leerlaufanteil
  (Pumpenlaufzeit ohne Verdichter) und Mischer-Impulse je Tag.
- **Stichprobenpuffer** (`tracking.py`): 7-Tage-Fenster je Raum und Kreis,
  getrennt nach Raum; alte Werte werden verworfen.
- **Sensoren je Raum** (nur mit Climate-Entity): Abweichung und Aufheizzeit,
  eigenes Gerät je Raum; Ventilposition ist optional (Livisi-Räume
  funktionieren ohne).
- **Sensoren je Kreis:** Pumpen-Leerlaufanteil und Mischer-Impulse, eigenes
  Gerät je Kreis.
- **Diagnose:** Raum-Rangliste als Sensor mit Räumen und Mittel je Kreis.
- **Tests:** reine Logik für Abweichung, Aufheizzeit, Leerlauf, Impulse und
  Fensterpruning; Integrationstest mit Climate-, Pumpen- und Mischerzuständen
  inklusive Raum ohne Regelung und Raum ohne Messwerte.

### Dokumentation
- `docs/architecture.md` §9 und `docs/assumptions.md` §10 zu Stichproben,
  Neustartverhalten und Livisi-Grenzen.

## 0.4.0b0 – 2026-11-17

### Neu
- **Geräteinventar** (`storage.py`): Pumpen, Thermostate und Hydraulik als
  eigener Speicher je Konfigurationseintrag; Felder je Bereich sind in
  `const.INVENTORY_FIELDS` festgelegt.
- **Änderungsverlauf:** jede echte Änderung wird mit Zeitstempel, altem und
  neuem Wert sowie optionaler Notiz protokolliert; unveränderte Werte nicht.
- **Roll-ups:** Tagesproben werden gespeichert, damit Vergleiche auch nach
  einem Recorder-Purge funktionieren; der laufende Tag wird übersprungen.
- **Dienste:** `update_inventory`, `log_change`, `compare_periods`,
  `export_report` (Markdown/JSON, mit Antwortdaten).
- **Ereignisse** `heizungsanalyse_inventory_changed` und
  `heizungsanalyse_period_comparison` für Automatisierungen.
- **Dokumentation:** `docs/services.md` mit Feldern, Beispielen und
  Rückgabewerten.
- **Tests:** Inventar und Verlauf, Persistenz, Roll-ups, alle Dienste und ein
  Quelltext-Test gegen steuernde Service-Aufrufe.

## 0.3.0b0 – 2026-11-17

### Neu
- **Analyseschicht** `analysis/` ohne Home-Assistant-Import: COP, COP-Kennlinie,
  Taktung (Starts pro Tag, Laufzeit je Zyklus), Zählerdifferenzen mit
  Reset-Erkennung, Heizkurve und Vorlauf-Abweichung (Median/P90).
- **Datenzugriff** `data_access.py` liest Tages- und Stundenstatistik des
  Recorders; ohne Recorder bleiben die Kennzahlen `unknown`.
- **Coordinator** im 5-Minuten-Takt: baut Tagesproben, wählt die Stromquelle
  (primär oder Ersatz) und weist sie an jedem COP aus.
- **Sensoren:** COP (7 Tage), COP (30 Tage), Verdichterstarts pro Tag,
  Laufzeit je Zyklus, Vorlauf-Abweichung, Tage mit Daten (diagnostisch).
- **Tests:** 14-Tage-Referenzfixture aus dem Plan (COP ca. 3,8, Starts 7 bis 13
  pro Tag), Zeitreihenaufbau, Zählerresets, Sensorzustände, fehlende Daten.

### Dokumentation
- Grenzen der Vorlauf-Abweichung und der Quellenwahl in
  `docs/assumptions.md` und `docs/architecture.md` ergänzt.

## 0.2.0b0 – 2026-11-17

### Neu
- **Pflichtquellen im Einrichtungsdialog:** Strom, Heizwärme, Außentemperatur
  und Verdichter-Status über Entity-Selectoren. Einheit, Geräteklasse und
  Verfügbarkeit werden geprüft; unpassende Entities werden abgelehnt.
- **Optionsdialog:** optionale Quellen (Ersatzstrom, Warmwasserwärme, Vor-/
  Rücklauf, Puffer, Abtauung, Heizstab, Verdichterstarts), Heizkreise und
  Räume anlegen und entfernen.
- **Regeln statt Raten:** doppelte Namen, unbekannte Kreise und das Entfernen
  eines noch belegten Kreises werden abgelehnt.
- **Rekonfiguration** der Pflichtquellen über *Neu konfigurieren*.
- **Datenmodell** `models.py` (reines Python, ohne HA-Import) für Heizkreise
  und Räume, inklusive stabiler Bezeichner aus Namen.
- **Tests:** Einheiten- und Verfügbarkeitsprüfung, Kreis- und Raumverwaltung,
  Räume ohne Thermostat, Modell-Roundtrip.

### Dokumentation
- `docs/assumptions.md` und `docs/architecture.md` um die M1-Entscheidung
  ergänzt: Kreise und Räume liegen als Listen in `entry.options`, nicht als
  Config-Subentries.

## 0.1.0b0 – 2026-11-17

### Neu
- **Repo-Gerüst (M0):** Integrationsordner `custom_components/heizungsanalyse`
  mit Manifest, Konstanten, minimalem Config-Flow und Auf-/Abbau des
  Konfigurationseintrags.
- **CI:** `hassfest`, HACS-Validierung, `ruff` und `pytest`.
- **Dokumentation:** `docs/assumptions.md` mit allen offenen Fragen und
  Annahmen, `docs/architecture.md` mit dem Abgleich zu raumklima-2.
