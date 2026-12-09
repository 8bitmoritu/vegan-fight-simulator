# Vegan Fight Simulator

- `index.html`: Testfassung des ganzen Spiels (Klassenzimmer, Fahrrad, Intro, Königsstraße, Bahn, Karlsaue). Startet immer von vorn.
- `level/`: Klassenzimmer-Cutscene und Fahrrad-Minigame als einzelne Dateien.
- `src/`, `sounds/`, `bauen.py`: Hauptspiel (ab Intro). Bauen: `python3 bauen.py src sounds spiel.html`
- Branch `moritz-minigame`: das Moritz-Minigame, noch nicht eingebaut.

Stand 08.12.2026. Die Dateien in `src/` und `level/fahrrad.html` wurden aus Testdateien und dem Projektstand
nachgebaut; maßgeblich bleiben die Dateien im claude.ai-Projekt.

## Branch `test`
`index.html` ist hier eine reine Testfassung mit Hauptmenü (Button oben rechts, Esc): jedes Level und jeder Kampf einzeln startbar. Gebaut mit `bauen_test.py`.
