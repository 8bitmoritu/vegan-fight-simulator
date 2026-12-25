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

Stand 19.12.2026, noch später (Branch `test`): Moritz-Minigame (`level/moritz-minigame.html`) auf Handy umgebaut: Hochformat (Bild 240 px breit, Höhe 400–480 je nach Bildschirm), keine Knöpfe mehr; Wischen in eine Richtung = ein Schritt dorthin, einfaches Tippen = nach vorne springen (ein Wisch/Tippen während des Sprungs wird kurz gemerkt), Pfeiltasten/WASD am Rechner. Schrift `VFSPixel` wie in den anderen Leveln. Wird das Handy quer gehalten, erscheint ein Hinweis „Bitte das Handy hochkant halten" (Spiel pausiert, „Trotzdem spielen" blendet ihn aus).
Umgekehrt zeigen alle anderen Level einen Hinweis „Bitte das Handy quer halten", wenn ein Touchgerät hochkant gehalten wird: Fahrrad (schon vorher), Klassenzimmer, und über `src/kern.txt` alle Level des Hauptspiels (Intro, Königsstraße, Kämpfe, Bahn, Karlsaue).
Neue Sounds in `sounds/` (8-Bit-Stil, mono, 11025 Hz, 4 Bit): `kuss` (aus Moritz' Aufnahme `kuss_sound.aup4`, nur auf 8-Bit-Stil gebracht; Lauras einsammeln), `wasser_plumps` (Platschen, Plätschern, zum Schluss drei laute „Gluck“ wie beim gierigen Wassertrinken; Ertrinken) und `ente_quack` (ein Quacker aus Moritz' Aufnahme `Duck_Quack_-_Sound_Effect_HD.mp3`, nur auf den 8-Bit-Stil gebracht).
Im Minigame kommen beim Aufkommen nach dem Sprung die Schritte der Karlsaue je nach Untergrund: `weg` (Kiesstart, Schienen), `gras` (Wiese, Seerosen leiser), `stein` (Straße, Stadt-Inseln, Flöße dumpfer). Die Enten (auf den Seerosen-Flüssen) quaken umso häufiger und lauter, je näher Moritz kommt, von der Seite, auf der sie schwimmen (Stereo), und gar nicht jenseits von 14 Einheiten.
In der Karlsaue (`src/karlsaue.txt`, `enteTon`) quaken ebenso nur die Enten (nicht die Gänse) am See, nach Abstand zu Laura/Moritz leiser und seltener (nichts jenseits von 14 Einheiten, höchstens ein Quacker alle 0,5–1 s insgesamt).
In `bauen_test.py` stehen die Sounds des Minigames in einer eigenen Namensliste (`@@FONT@@` und `@@SND:…@@` werden für das Minigame dort ersetzt).

Später am 19.12.2026 (Branch `test`), Minigame: Moritz und Laura sind auf dem Bildschirm immer gleich groß (`HREF`, 32 px), egal wo sie stehen. Lauras erscheinen halb so oft (`verteile`: 30 % der Reihen statt 60 % haben mindestens eine). Gegen das Ruckeln: kein Clipping mehr beim Zeichnen von Texturen (vorher rund 360 Clip-Pfade pro Bild; `quad` zeichnet jetzt waagerechte Streifen oder eine einzige affine Abbildung), Wellen als Rechtecke, Schienen und Fahrbahnmarkierungen nur im sichtbaren Bereich, und Fahrzeuge/Enten werden nur in den Reihen um Moritz bewegt (die Reihenliste wächst mit jedem Schritt).

Stand 19.12.2026, später noch (Branch `test`):
- Schritte in der Königsstraße hängen am Laufbild, nicht mehr an einem festen Takt: `schrittNachBild` (Laura, Schritt bei jedem zweiten Bildwechsel nach der Strecke) und `passantSchritt` (Passanten, nach ihrem Tempo) in `src/karlsaue.txt`; Ton ist `stein`, bei Passanten mit dem Abstand zu Laura leiser (bis 16 Einheiten).
- Bahn-Geräusch `rad_bahn` gilt jetzt auch im Hauptspiel: auf der Straße hat jede fahrende Bahn ihre eigene Schleife (Abstand, Doppler mit `BT.CS=43`, Seite; eine stehende Bahn verstummt), `bahnTon` und `bahnKette` in `src/koenigsstrasse.txt`; in der Bahnfahrt rollt es ab dem Anfahren und wird mit den Kopfhörern dumpfer (`tramRollen` in `src/bahn.txt`).
- „Bitte tippen" (`src/kern.txt`, `level/fahrrad.html`, Startseite in `bauen_test.py`): erst geht der Schirm ganz weg, dann beginnen Musik und Inhalt. Das Tippen oder die Taste, die den Schirm wegnimmt, geht nicht ans Spiel weiter (vorher übersprang Enter die Anfangsszene). In der Story-Kette (Ton läuft schon) erscheint der Schirm nicht.
- Die allererste Seite (Startseite der Testfassung) zeigt oben einen Pfeil nach oben mit dem Hinweis, die Symbolleiste des Browsers für mehr Immersion auszublenden.
Später am 19.12.2026 (Branch `test`), Minigame: Moritz und Laura sind auf dem Bildschirm immer gleich groß (`HREF`, 40 px), egal wo sie stehen. Lauras erscheinen halb so oft (`verteile`: 30 % der Reihen statt 60 % haben mindestens eine). Gegen das Ruckeln: kein Clipping mehr beim Zeichnen von Texturen (vorher rund 360 Clip-Pfade pro Bild; `quad` zeichnet jetzt waagerechte Streifen oder eine einzige affine Abbildung), Wellen als Rechtecke, Schienen und Fahrbahnmarkierungen nur im sichtbaren Bereich, und Fahrzeuge/Enten werden nur in den Reihen um Moritz bewegt (die Reihenliste wächst mit jedem Schritt).

Stand 19.12.2026, spaeter (Branch `test`): Story-Screens im Story Mode. Titelkarte (Kapitelname gelb, darunter der Text, der Buchstabe fuer Buchstabe getippt wird; Tippen ueberspringt, sonst geht es nach ein paar Sekunden von selbst weiter). Sie erscheinen: `prolog` (direkt nach „Story Mode“, vor dem Klassenzimmer), `klassenzimmer` (nach dem Klassenzimmer, vor dem Fahrrad), `fahrrad` (nach dem Fahrrad bzw. „Fahrrad fertig“, vor dem Intro/der Koenigsstrasse) und `karlsaue` (nach der Bahn, vor der Karlsaue).
Die Texte stehen in `story/texte.json` (aktuell Platzhalter, nur dort aendern; `bauen_test.py` baut sie ein). Im Hauptmenue gibt es die Gruppe „Story-Screens“, um jeden Screen einzeln anzusehen.
Technik: Der Rahmen (`bauen_test.py`) zeigt die Screens zwischen den Leveln. Nur der Screen vor der Karlsaue kommt aus dem Hauptspiel: `storyScreen("karlsaue")` in `src/bahn.txt` (vor `toPark()`) fragt ihn beim Rahmen an und wartet; ohne Rahmen (`window.VFS_STORY` nicht gesetzt) geht es sofort weiter.


## Dreh-Hinweis mit echter Pause (Testmenü)
Auf Touchgeräten zeigt das Testmenü in der falschen Haltung einen Vollbild-Hinweis (Startbildschirm und alle Level: quer halten, Moritz-Minigame: hochkant). Solange er sichtbar ist, steht alles still: Animationsframes, Timer, Intervalle, Ton (AudioContext) und CSS-Animationen. Die Zeit läuft danach nahtlos weiter, es geht nichts verloren. Umgesetzt in `bauen_test.py` (Zeitsteuerung `ZS`, in Menü und jedes Level eingefügt, `drehPruefen()`). Die Hinweise in den einzelnen Levels bleiben für den Einzelbetrieb.

Stand 24.12.2026 (Branch `test`): Lauras Redesound `laura_reden` (aus `laura_reden_2.aup4`, 8-Bit-Stil, mono, 11025 Hz, 4 Bit) läuft bei jeder Sprechblase, in der Laura etwas sagt. Dauer nach der Textlänge (0,08 s je Zeichen, höchstens so lange wie die Blase zu sehen ist), länger als die Aufnahme: geloopt. Im Hauptspiel `lauraTon(text, sichtbar)` / `lauraStop()` in `src/kern.txt`, im Moritz-Minigame `Ton.laura(text)`. Neue Sprechblasen von Laura bitte damit vertonen; Denkblasen (`#lsay` in der Königsstraße, `#tbub` in der Bahn) bleiben stumm.

Stand 24.12.2026, Kämpfe (Branch `test`): `musik_kampf` (77,18 s; das Schlagzeug-Vorspiel läuft einmal, danach Schleife von 5,18 s bis 77,18 s, also ab dem Einsatz des Gitarrenriffs; gilt für alle drei Kämpfe), `wurstpeitsche` und `baerenbrueller` (Lauras Angriffe, `sfx` in `src/kern.txt`), `dietrich_herz_reden` (geloopt, solange Dietrichs Sprechblase zu sehen ist, und einmal beim K.o.) und `dietrich_herz_schmerz_1`–`3` (zufällig bei Schaden). Alle im 8-Bit-Stil (mono, 11025 Hz, 4 Bit).

Stand 24.12.2026, später (Branch `test`): Startbildschirm hat den Knopf „Sounds“ mit Reglern für Musik und Geräusche (0–100 %, 100 % = bisherige Lautstärke; gespeichert als `vfs-vol-musik` / `vfs-vol-fx`). Beim Regeln der Geräusche erklingt der Knopf-Klick. Umgesetzt in `bauen_test.py`: was zum Ausgang verbunden wird, zählt als Geräusch, außer der Knoten trägt `__vfsMusik=1`. Neue Musik bitte so markieren bzw. im Hauptspiel über `MM` (statt `MG`) verbinden.

Stand 24.12.2026, abends (Branch `test`): `dietrich_muenzen` (erzeugtes Münzenklimpern bei Dietrichs Sozialkürzung, `cuts()`) und `wurstpeitsche` mit härterem Knall, Wumms und Nachhall im Abgang. Beide im 8-Bit-Stil.

Stand 24.12.2026, nachts (Branch `test`): Redeton läuft nur, solange die Wörter entstehen (geloopt oder abgeschnitten). Kampfblasen: `lauraSagt` (`src/kern.txt`) bzw. `herzTippt`; Karlsaue (Bank, Burritos) und Moritz-Minigame tippen ihre Blasen jetzt auch Buchstabe für Buchstabe (0,08 bzw. 0,05 s je Zeichen). Neue vertonte Blasen bitte genauso bauen.

Stand 25.12.2026 (Branch `test`): Koenigsstrasse (samt Intro): Laura traegt blaue Sportjacke, weite dunkelblaue Hose und weisse Schuhe (`lauraKleid`, `W_STRASSE`, `laura(kleid)`); Kampf, Bahn und Park unveraendert. Story-Screens gehen erst nach 7 s + 55 ms je Zeichen von selbst weiter (`bauen_test.py`), Tippen geht wie bisher sofort.

Stand 25.12.2026, Story-Ende (Branch `test`): Auf der Bank in der Karlsaue folgen auf den Burrito-Satz Übergabe (ohne sichtbares Essen, nur Gesten; Moritz rückt heran), „Boah sind die lecker.“, gemeinsames Essen; Parkmusik aus beim Schwarzbild (neue Melodie folgt), Kamera gleitet auf den See, Credits als Spiegelung im See (`CREDITS` in `src/karlsaue.txt`) und die Errungenschaft „Minispiele“ (`vfs-story-ende`). Ablauf und Zeiten: `parkEndeTick`/`EN`. Im Minispiele-Menü gibt es jetzt auch Moritz-Minigame und die drei Kämpfe, mit „Zurück“-Knopf oben rechts (`bauen_test.py`, `data-mini`).

Stand 25.12.2026, Endmelodie (Branch `test`): `musik_ende` (96 s, aus Moritz' `endmelodie2.wav`, 8-Bit-Stil, mono, 11025 Hz, 4 Bit mit mitlaufender Huellkurve, damit das Ausklingen erhalten bleibt) startet mit den Credits. Die Credits laufen nach der Audio-Zeit, mit dem Songende kommt die Errungenschaft (`CR_*` in `src/karlsaue.txt`). Dialog und Gesten der Endszene etwas langsamer (`EN`).

Stand 25.12.2026, Feinschliff (Branch `test`): Zwischen „Story Mode“ und Prolog 3 s laenger schwarz. Klassenzimmer im Story Mode: die Szene beginnt erst 2,5 s nach Beginn der Einblendung, das Beamer-Rauschen blendet mit dem Bild ein (`vfsEin`). Fahrrad: neue Erklaerkarten am Start und neues Schlussbild (`siegBild`, „Tippen“ blinkt). Bahnen auf der Koenigsstrasse 35 % leiser. Tuer-Geraeusch in der Bahn (`bahn_tuer_auf`, `bahn_tuer_zu`, erzeugt, 8-Bit-Stil). Ton: alle Level, auch aus dem Menue gestartet, nutzen die eine Ton-Ausgabe der Startseite (`VFS_TON`), gegen den Totalausfall nach der Bahn auf dem iPhone. Neue Level bitte auch so anbinden (`geteilterTon` in `src/kern.txt`).
Stand 25.12.2026, Endszene ueberarbeitet (Branch `test`): Sprechblasen mit fester Groesse ueber den Koepfen; zu den Credits weiche Blende auf eine Einstellung nah hinter den beiden (Koepfe/Schultern, davor der See); Credits als scharfe Schrift mit Spiegelbild; die beiden unterhalten sich (Koepfe zueinander, Blase mit drei Punkten); beim Ausklingen pulsierendes Herz (`CR_NACH`, `herzBild`).

Stand 25.12.2026, Menue-Knopf (Branch `test`): Statt „Musik an/aus“ gibt es in den Leveln „♪ Menü“ (Taste M). Es oeffnet die Regler von „Sounds“ (`tonMenue` in `bauen_test.py`), Spiel und Ton stehen bis „Weiter spielen“; solange darf nichts den Ton wieder starten (`tonGehalten` in `src/kern.txt`). Der Musik-Knopf im Startbildschirm ist weg.

Stand 25.12.2026, Endszene Feinschliff (Branch `test`): Statt der Nahaufnahme (ersetzt den Stand davor) hebt sich die Kamera zu den Credits nur leicht (`CR_CAM`), das Paar bleibt sichtbar auf der Bank; das Spiegelbild spart die beiden aus. Zur Errungenschaft ein kurzes Bing (`erfolg_bing`). Die Einblendung bleibt 4,5 s stehen, dann blendet die Szene von selbst aus und der Startbildschirm blendet ein (`bauen_test.py`).

Stand 25.12.2026, Credits weiter hinten (Branch `test`): kleinere Schrift naeher am anderen Ufer, je Eintrag moeglichst eine Zeile, Spiegelbild auf dem Wasser; in der Szene auf der Bank ist das Steuerrad ausgeblendet (`steuerrad()` in `src/karlsaue.txt`).

Stand 25.12.2026, Lars-Toene (Branch `test`): `lars_reden` (geloopt, solange Lars' Sprechblase tippt, `larsSagt` in `src/kampf3-lars.txt`), `lars_schaden_1`-`3` (zufaellig bei Schaden) und `lars_besiegt` (beim K.o. bzw. wenn er abgefuehrt wird). Aus Moritz' `.aup4`-Aufnahmen, 8-Bit-Stil, mono, 11025 Hz, 4 Bit.

Spielerfassung (Branch `main`): dasselbe Spiel ohne das Test-Sprungmenue. Bauen mit `python3 bauen_test.py spiel` (sonst wie `test`). `main` wird nur auf ausdrueckliche Ansage aktualisiert.

Stand 25.12.2026, Bahn und Story (Branch `test`): Laura traegt in der Bahn die Kleidung aus der Koenigsstrasse (`bahnLaura`). Story-Screens tippen mit `schreibmaschine` (erzeugt, 8-Bit-Stil, mono, 11025 Hz, 4 Bit). Gegen den fehlenden Ton nach der Bahn: ab dem Story-Screen vor der Karlsaue legt der Rahmen beim naechsten Tippen eine neue Tonausgabe an (`tonErneuern`, `tonWechsel` in `src/kern.txt`); auf dem iPhone noch nicht bestaetigt.

Stand 25.12.2026 spaet: `tonErneuern`, `tonWechsel` und die Ton-Anzeige wieder entfernt (Ton auf iPhone SE 2022, Safari, weiter weg). In der Karlsaue bricht dort `outline` (`getImageData`) mit InvalidStateError ab; Verdacht: Speicher voll.

Stand 25.12.2026: Speicherleck beim Atmen der stehenden Passanten behoben (`src/karlsaue.txt`); beim Blick aus der Bahn entstanden tausende Bilder. Wahrscheinliche Ursache fuer Fehler und Tonausfall auf dem iPhone, dort noch nicht bestaetigt.

Stand 25.12.2026: Nach der Bahn laedt der Rahmen die Karlsaue frisch als eigenes Level (`karlsaueFrisch`), weil dem iPhone SE trotz Leck-Fix der Grafikspeicher ausging (Menschen unsichtbar, Ton weg beim Herauszoomen).
