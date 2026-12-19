# Vegan Fight Simulator

- `index.html`: Testfassung des ganzen Spiels (Klassenzimmer, Fahrrad, Intro, Königsstraße, Bahn, Karlsaue). Startet immer von vorn.
- `level/`: Klassenzimmer-Cutscene und Fahrrad-Minigame als einzelne Dateien.
- `src/`, `sounds/`, `bauen.py`: Hauptspiel (ab Intro). Bauen: `python3 bauen.py src sounds spiel.html`
- Branch `moritz-minigame`: das Moritz-Minigame, noch nicht eingebaut.

Seit 10.12.2026 ist dieses Repository der maßgebliche Stand. Die Dateien im claude.ai-Projekt sind veraltet und werden nicht mehr gepflegt.

## Arbeitsweise
- Änderungen gehen nur in den Branch `test`. `main` wird erst auf ausdrückliche Ansage aktualisiert.
- Reihenfolge: 1. aktuellen Stand von `test` holen, 2. nur die Datei des Levels in `src/` ändern (Gemeinsames steht in `src/kern.txt` und betrifft alle Level), 3. `index.html` neu bauen (`bauen.py`, dann `bauen_test.py`), 4. alles zusammen hochladen.
- Schrift: überall die Pixelschrift `VFSPixel` (5x7, fett, Umlaute). Sie liegt als `fonts/pixel.b64` (WOFF) im Repo, gebaut mit `python3 fonts/pixel_bauen.py` (braucht `pip install fonttools`); im Quelltext steht nur `@@FONT@@`, `bauen.py`/`bauen_test.py` setzen sie ein. Für Text in Canvas gilt: Schriftgröße 10 oder 20 px (1 bzw. 2 Bildschirmpixel pro Schriftpixel), Koordinaten ganzzahlig.
- Neue Sounds: eigene `.b64`-Datei in `sounds/`, im Quelltext nur der Platzhalter `@@SND:name@@`; im 8-Bit-Stil der vorhandenen Sounds (mono, 11025 Hz, 4 Bit).
- Getestet wird über die `index.html` in diesem Branch.

## Branch `test`
`index.html` ist hier eine reine Testfassung mit Hauptmenü (Button oben rechts, Esc): jedes Level und jeder Kampf einzeln startbar. Gebaut mit `bauen_test.py`.

Stand 09.12.2026 (Branch `test`): Karlsaue mit Sounds. Neue Sounds in `sounds/`: `musik_karlsaue` (startet mit dem Schriftzug), `handy_an`, `senden`, `tippen`, `gras`, `weg`
(Schritte auf Wiese und auf Kiesweg, auch bei Spaziergängern in der Nähe). Alle im 8-Bit-Stil (mono, 11025 Hz, 4 Bit), nur `tippen` ist der Originalton.

Stand 19.12.2026 (Branch `test`): Fahrrad mit Welt-Ton und Chat-Sounds. Neu in `sounds/`: `rad_bahn` (Schleife aus Rollen und Motorbrummen der Bahn, 8-Bit-Stil mit 4 Bit) und `tippen_hell` (`tippen` etwas höher und heller, wie das Original unbearbeitet).
Die Bahn ist ab dem Warnzeichen zu hören: Lautstärke und Dumpfheit folgen dem Abstand, die Tonhöhe dem Doppler-Effekt (Spiel-Schallgeschwindigkeit `CS=100` in `level/fahrrad.html`), und neben einem parkenden Auto kommen kurze Spiegelungen dazu. Der Chat am Ende nutzt `handy_an`, `tippen_hell` und `senden`.
Neue Sounds in `level/fahrrad.html` müssen in `bauen_test.py` in der Namensliste der Fahrrad-Sounds stehen.

Stand 19.12.2026, später (Branch `test`): Im Hauptmenü gibt es „Fahrrad fertig" (startet direkt bei der Ankunft: Rad anschließen mit Schloss-Klack `rad_schloss`, Handy, Chat; Moritz behält die Kopfhörer bis zum Ende auf) und „Moritz-Minigame" (Gruppe „Noch nicht im Spiel"). `level/moritz-minigame.html` ist die unveränderte Datei aus dem Branch `moritz-minigame`; im Hauptspiel ist es weiterhin nicht eingebaut.
In `bauen_test.py` steht `WEITER` (welcher Menüpunkt nach „Tippen für weiter" folgt) und die Menügruppen werden nach Namen gesammelt, damit neue Einträge hinten angehängt werden können, ohne die Reihenfolge der Level zu verschieben.
