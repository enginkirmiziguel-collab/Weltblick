# Weltblick online stellen – Schritt für Schritt

Diese Anleitung bringt deine Seite kostenlos ins Internet. Die Nachrichten
erneuern sich danach alle 15 Minuten von selbst. Du brauchst nur einen
kostenlosen GitHub-Account und etwa 20 Minuten.

## Was ist in diesem Ordner?

| Datei | Wozu |
|---|---|
| `index.html` | Die Webseite selbst |
| `feeds.py` | Das Programm, das die Nachrichten von den Quellen abholt |
| `quellen.py` | Die Liste aller Nachrichtenquellen (rund 180 unabhängige Seiten aus über 25 Ländern) |
| `laender.json` | Alle Länder mit deutschem und englischem Namen, damit das Programm erkennt, um welches Land es geht |
| `news.json` | Die abgeholten Nachrichten (wird automatisch neu geschrieben) |
| `.github/workflows/nachrichten.yml` | Der Zeitplan: startet `feeds.py` alle 15 Minuten |

## So funktioniert es

1. GitHub startet alle 15 Minuten das Programm `feeds.py`.
2. Es holt die Feeds aller Quellen aus `quellen.py`, für die wichtigsten Länder jeweils mindestens fünf.
3. Jede Meldung wird automatisch einem Thema, Unterthema und Land zugeordnet.
4. Alles landet in `news.json`, und die Seite zeigt es an. Ein offenes Browserfenster lädt alle 10 Minuten neu.

## Schritt 1: GitHub-Account anlegen
Gehe auf github.com und registriere dich kostenlos.

## Schritt 2: Neues Projekt (Repository) anlegen
1. Klicke oben rechts auf **+** und dann **New repository**.
2. Name: zum Beispiel `weltblick`.
3. Wähle **Public** (nötig für die kostenlose Webseite).
4. Klicke **Create repository**.

## Schritt 3: Dateien hochladen
1. Klicke im neuen Repository auf **uploading an existing file**.
2. Ziehe **alle Dateien und den Ordner `.github`** aus diesem ZIP hinein.
   Tipp: Der Ordner `.github` ist auf manchen Computern versteckt. Auf dem Mac
   zeigst du ihn mit Cmd + Shift + Punkt an, unter Windows über
   „Ansicht → Ausgeblendete Elemente“.
3. Klicke **Commit changes**.

## Schritt 4: Die Webseite einschalten
1. Im Repository auf **Settings** → links **Pages**.
2. Bei **Source**: **Deploy from a branch**, Branch **main**, Ordner **/ (root)**.
3. **Save**. Nach 1–2 Minuten steht oben deine Adresse, z. B.
   `https://DEINNAME.github.io/weltblick/`.

## Schritt 5: Den Nachrichten-Zeitplan starten
1. Im Repository auf **Actions**. Falls gefragt: **I understand my workflows, go ahead and enable them**.
2. Links **Nachrichten aktualisieren** anklicken → rechts **Run workflow**.
3. Nach etwa einer Minute ist `news.json` mit frischen Nachrichten gefüllt.
   Ab jetzt passiert das alle 15 Minuten von selbst.

Fertig! Öffne deine Adresse aus Schritt 4.

## Quellen ändern oder hinzufügen
Öffne `quellen.py` auf GitHub (Stift-Symbol zum Bearbeiten) und ergänze eine
Zeile in der Liste `QUELLEN`, zum Beispiel:

```python
("Name der Seite", "https://ADRESSE-DES-RSS-FEEDS", None, "tr", "presse"),
```

Nach jedem Lauf zeigt GitHub unter **Actions** einen Bericht: „OK“ oder „FEHLER“
für jede Quelle. Nicht alle Adressen konnten vorab getestet werden. Quellen mit
FEHLER kannst du löschen oder mit `#` davor abschalten.

Wird eine Meldung falsch einsortiert, ergänze ein Stichwort in `UNTERTHEMEN`
oder `LAENDER_EXTRA` in `feeds.py`.

## Wichtig, bevor die Seite öffentlich wird
- **Impressum:** Trage deinen echten Namen, deine Anschrift und deine E-Mail in `index.html` ein (Abschnitt „Impressum“). Das ist in Deutschland Pflicht.
- **Datenschutzerklärung:** Lass sie mit einem Generator erstellen (z. B. von einer Anwaltskanzlei oder datenschutz-generator.de), sobald Werbung oder Statistik dazukommt.
- **Urheberrecht (vorsichtiger Modus ist eingeschaltet):** Bei normalen Verlagen speichert das Programm nur die Schlagzeile, den Namen der Quelle und den Link zum Originalartikel – keinen Anrisstext und kein Bild. Nur Quellen mit freier Lizenz (z. B. Creative Commons oder gemeinfrei wie NASA) zeigen einen kurzen Text und ein Bild. Jede Meldung trägt sichtbar „Quelle: …“ und die Art der Quelle, und die Seite weist darauf hin, dass alle Meldungen **ohne Gewähr** sind. Das ist die vorsichtigste übliche Variante, aber keine Garantie: Lass das Konzept vor dem Start mit Werbung von einem Anwalt für Medienrecht prüfen.
- **Kostenpflichtige Inhalte:** Manche Quellen (z. B. Financial Times, Haaretz) haben eine Bezahlschranke. Weltblick übernimmt davon nie Inhalte, sondern zeigt nur die frei verfügbare Schlagzeile und verlinkt auf die Originalseite.
- **Nutzungsbedingungen der Feeds:** Einige Verlage erlauben ihre Feeds nur für private Nutzung. Prüfe das bei jeder Quelle, bevor du mit Werbung Geld verdienst.

## Videos und Fotos
- **Videos:** In `quellen.py` unter `VIDEO_KANAELE` stehen die YouTube-Kanäle (tagesschau, DW News, BBC News). Die Videos werden nicht kopiert, sondern über den offiziellen YouTube-Player eingebettet – und erst geladen, wenn ein Besucher draufklickt (Zwei-Klick-Lösung für den Datenschutz). Das gehört später auch in die Datenschutzerklärung.
- **Hintergrund-Fotos:** Das Programm holt die „Bilder des Tages“ von Wikimedia Commons. Sie sind frei lizenziert; Titel, Fotograf und Lizenz stehen immer unten links auf der Seite. Besucher können oben zwischen „Erde“ und „Fotos“ umschalten.
- **Vereinslogos** werden bewusst nicht verwendet (geschützte Marken). Stattdessen zeigt die Seite Kürzel in Vereinsfarben, z. B. BVB in Schwarz-Gelb.

## Lagekarte (Kategorie Krieg)
Das Programm erkennt in Kriegsmeldungen Orte wie Kiew, Charkiw, Gaza oder El Fasher (Liste `ORTE` in `feeds.py`) und setzt sie als Punkte auf die Lagekarte. Weitere Orte kannst du dort ergänzen; die Koordinaten stehen in `index.html` in der Liste `PLACES`. Es werden bewusst keine Frontverläufe gezeichnet.

## Kennzeichnung der Quellen
Jede Meldung zeigt die Quelle und ihre Art: öffentlich-rechtlich, Verlag, unabhängig und spendenfinanziert, unabhängiges Exil-Medium (zusätzlich „ohne Gewähr“) oder Staatsmedium (TRT). Die Einteilung steht am Ende von `quellen.py` und lässt sich dort ändern.

## Später: eigene Adresse
Statt `DEINNAME.github.io` kannst du eine eigene Adresse wie `weltblick.de`
kaufen (ca. 1 € pro Monat) und unter **Settings → Pages → Custom domain** eintragen.
