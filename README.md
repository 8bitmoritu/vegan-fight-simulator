# Vegan Fight Simulator

- `index.html`: Testfassung des ganzen Spiels (Klassenzimmer, Fahrrad, Intro, Königsstraße, Bahn, Karlsaue). Startet immer von vorn.
- `level/`: Klassenzimmer-Cutscene und Fahrrad-Minigame als einzelne Dateien.
- `src/`, `sounds/`, `bauen.py`: Hauptspiel (ab Intro). Bauen: `python3 bauen.py src sounds spiel.html`
- Branch `moritz-minigame`: das Moritz-Minigame, noch nicht eingebaut.

Seit 10.12.2026 ist dieses Repository der maßgebliche Stand. Die Dateien im claude.ai-Projekt sind veraltet und werden nicht mehr gepflegt.

## Arbeitsweise
- Änderungen gehen nur in den Branch `test`. `main` wird erst auf ausdrückliche Ansage aktualisiert.
- Reihenfolge: 1. aktuellen Stand von `test` holen, 2. nur die Datei des Levels in `src/` ändern (Gemeinsames steht in `src/kern.txt` und betrifft alle Level), 3. `index.html` neu bauen (`bauen.py`, dann `bauen_test.py`), 4. alles zusammen hochladen.
- Neue Sounds: eigene `.b64`-Datei in `sounds/`, im Quelltext nur der Platzhalter `@@SND:name@@`; im 8-Bit-Stil der vorhandenen Sounds (mono, 11025 Hz, 4 Bit).
- Getestet wird über die `index.html` in diesem Branch.

## Branch `test`
`index.html` ist hier eine reine Testfassung mit Hauptmenü (Button oben rechts, Esc): jedes Level und jeder Kampf einzeln startbar. Gebaut mit `bauen_test.py`.

Stand 09.12.2026 (Branch `test`): Karlsaue mit Sounds. Neue Sounds in `sounds/`: `musik_karlsaue` (startet mit dem Schriftzug), `handy_an`, `senden`, `tippen`, `gras`, `weg`
(Schritte auf Wiese und auf Kiesweg, auch bei Spaziergängern in der Nähe). Alle im 8-Bit-Stil (mono, 11025 Hz, 4 Bit), nur `tippen` ist der Originalton.
