# Feed me! 🐘🎨

Ein physisches Lernspiel für Vorschulkinder: Ein Tier erscheint auf dem Bildschirm und wünscht sich Futter in einer bestimmten Farbe. Das Kind drückt die passende farbige Taste – eine Lichterkette trägt die „Futter-Farbe" sichtbar zum Tier, und das Tier bedankt sich (oder sagt „Bäh", wenn es die falsche Farbe war).

![Die vier Tiere im Spiel](docs/assets/images/animals.jpg)

▶️ **Demo-Video:** folgt (wird nächste Woche gedreht)

**Team:** [Giulia Breda](https://github.com/giuliaaa11), [Elias Benz](https://github.com/el1asb)  
**Kurs:** Physical Computing, OST – Herbstsemester 2026

[English README version](README.md)

---

## Inhaltsverzeichnis
- [Konzept](#konzept)
- [Spielablauf](#spielablauf)
- [Zentrale Interaktionen](#zentrale-interaktionen)
- [Voraussetzungen](#voraussetzungen)
- [Aufbau](#aufbau)
- [Code-Überblick](#code-überblick)
- [Credits & Lizenz](#credits--lizenz)
- [Feedback und Fragen](#feedback-und-fragen)

---

## Konzept

**Die Idee.** „Feed me!" ist ein kleines Spiel, bei dem Kinder Tiere mit der richtigen Farbe füttern. Auf einem kleinen Bildschirm erscheint ein Tier (Elefant, Giraffe, Löwe oder Zebra) und wünscht sich per Ton Futter in einer zufälligen Farbe. Das Kind ordnet die Farbe zu, indem es die passende von vier farbigen Tasten drückt. Eine Lichterkette trägt die gewählte Farbe sichtbar zum Tier. Stimmt die Farbe, bedankt sich das Tier und verschwindet, und das nächste Tier kommt. Ist sie falsch, gibt es ein „Bäh" und das Kind darf es nochmal versuchen.

**Zielgruppe.** Vorschulkinder (ca. 3–6 Jahre), die Farben kennenlernen und zuordnen. Das Tempo ist bewusst langsam und ruhig gehalten, damit kleine Kinder ohne Stress mitkommen.

**Warum physisch statt App?** Grosse, bunte Tasten zum Drücken und eine sichtbare Lichtbewegung sprechen kleine Kinder viel direkter an als ein Touchscreen. Greifen und Drücken statt Wischen, echte Knöpfe statt Glasfläche, und mehrere Kinder können gemeinsam davorstehen. Es gibt keinen Bildschirm-Stress – das Objekt lädt zum Ausprobieren ein.

---

## Spielablauf

1. **Gerät einschalten.** Der Bildschirm ist leer, das Spiel wartet.
2. **Play drücken.** Nach einer kurzen Pause (kindgerecht) startet das Spiel.
3. **Tier erscheint.** Ein zufälliges Tier wird angezeigt und bleibt kurz stehen, damit das Kind es wahrnehmen kann (nie zweimal dasselbe Tier direkt hintereinander).
4. **Farbwunsch.** Das Tier sagt per Ton, welche Farbe Futter es möchte.
5. **Kind drückt eine Farbtaste:**
   - **Falsche Farbe:** Das Licht fährt in dieser Farbe zum Tier, es ertönt ein „Bäh", das Licht fährt zurück – das Kind darf es erneut versuchen.
   - **Richtige Farbe:** Das Licht fährt zum Tier, das Tier sagt „Danke" und verschwindet.
6. **Nächstes Tier** erscheint, und es geht bei Schritt 4 weiter.
7. **Stop** kann jederzeit gedrückt werden: Das Tier verschwindet und das Spiel pausiert, bis wieder Play gedrückt wird.

---

## Zentrale Interaktionen

| Aktion des Kindes | Komponente (Eingabe) | Reaktion des Systems (Ausgabe) |
|---|---|---|
| **Play** drücken | Taster (Button-Brick) | Spiel startet, erstes Tier erscheint |
| **Farbtaste** rot / blau / grün / gelb | 4-Tasten-Farbmodul | Lichterkette trägt die Farbe zum Tier; **richtig →** „Danke"-Ton, Tier verschwindet; **falsch →** „Bäh"-Ton |
| **Stop** drücken | Taster (Button-Brick) | Tier verschwindet, Spiel pausiert |
| *(Ausgabe)* Tier anzeigen | OLED-Display | zeigt ein zufälliges Tier |
| *(Ausgabe)* Futter-Farbe | NeoPixel-Streifen (20 LEDs) | Lichtanimation zum bzw. vom Tier |
| *(Ausgabe)* Rückmeldung | DFPlayer + Lautsprecher | Farbwunsch, „Danke", „Bäh" |

### Zustandsdiagramm

```mermaid
stateDiagram-v2
    [*] --> Leerlauf

    Leerlauf --> TierZeigen: Play gedrückt (kurze Pause)

    TierZeigen --> Farbwunsch: zufälliges Tier anzeigen + Pause zum Wahrnehmen
    Farbwunsch --> WartenAufTaste: zufällige Farbe wählen + per Ton ansagen

    WartenAufTaste --> FalscheFarbe: falsche Farbtaste gedrückt
    WartenAufTaste --> RichtigeFarbe: richtige Farbtaste gedrückt
    WartenAufTaste --> Leerlauf: Stop gedrückt

    FalscheFarbe --> WartenAufTaste: LED fährt zum Tier → „Bäh"-Ton → LED fährt zurück → nochmal versuchen

    RichtigeFarbe --> TierZeigen: LED fährt zum Tier → „Danke"-Ton → Tier verschwindet → nächstes Tier
```

**Design-Entscheidungen.** Bewusst langsames Tempo (Pausen zwischen den Schritten), damit kleine Kinder nicht überfordert werden. Die Farbe wird unabhängig vom Tier zufällig gewählt – es geht ums Farbenzuordnen, nicht um Wissen über das Tier. Kein Zeitdruck und kein „Game Over": Bei falscher Farbe darf immer weiterprobiert werden.

---

## Voraussetzungen

### Hardware (Stückliste)

| Komponente | Modell / Typ | Anzahl | Hinweise |
|---|---|---|---|
| Mikrocontroller | Arduino Nano ESP32 | 1 | |
| Breakout-Shield | Terminal-/Erweiterungs-Shield für Nano ESP32 | 1 | Nano steckt darauf; Schraubklemmen + JST-Anschlüsse |
| Display | OLED SH1106, 128×64, I2C | 1 | zeigt die Tiere |
| LED-Streifen | NeoPixel / WS2812, 20 LEDs | 1 | „Futter"-Lichtanimation |
| Soundmodul | DFPlayer Mini + microSD | 1 | spielt die Töne ab |
| Lautsprecher | klein (z. B. 3 W) | 1 | an SPK_1 / SPK_2 des DFPlayer |
| Farbtasten | 4-Tasten-Farbmodul | 1 | rot / gelb / blau / grün |
| Steuertasten | Button-Brick (Button Switch, einzeln) | 2 | Play und Stop |
| Gehäuse | Sperrholz 3 mm, lasergeschnitten | 2 | vorderes + hinteres Gehäuse (siehe Aufbau) |
| Gummischlauch | flexibler Schlauch | 1 | verbindet die beiden Holzgehäuse, führt LED-Streifen + Kabel |
| Magnetische Steckverbinder | Magnet-Stecker/Buchse-Paar | 2 | an beiden Enden des Gummischlauchs (je einer pro Gehäuse), damit die Kästen zusammengesteckt werden können |
| Stromversorgung | Powerbank (USB-C) | 1 | für den Betrieb ohne PC |
| Kleinteile | Kabel, Jumperkabel, Lötmaterial / Steckverbinder | – | |

Die Stückliste liegt auch als [`hardware/BOM.csv`](hardware/BOM.csv).

### Software
- **MicroPython** (Firmware für den Arduino Nano ESP32)
- **Arduino MicroPython Installer** (zum Aufspielen der Firmware)
- **VS Code** mit MicroPython-Erweiterung

### Bibliotheken

| Bibliothek | Zweck | Quelle / Version |
|---|---|---|
| `mp_button` | Entprellte Taster-Abfrage | [ubidefeo/MicroPython-Button](https://github.com/ubidefeo/MicroPython-Button) (über den Kurs) |
| `sh1106` | Ansteuerung des OLED-Displays | [robert-hh/SH1106](https://github.com/robert-hh/SH1106) |
| `dfplayer` | Ansteuerung des DFPlayer Mini | [sebromero/micropython-dfplayer](https://github.com/sebromero/micropython-dfplayer) (OST-Kurs) |
| `neopixel` | LED-Streifen | in MicroPython enthalten |
| `framebuf`, `machine`, `time`, `random` | Grafik, Pins, Zeit, Zufall | in MicroPython enthalten |

---

## Aufbau

### Verkabelung

**Pin-Belegung (Arduino Nano ESP32):**

| Signal | Pin | Komponente |
|---|---|---|
| I2C SCL | D8 | OLED-Display |
| I2C SDA | D9 | OLED-Display |
| LED Daten | D5 | NeoPixel-Streifen |
| UART TX | TX | DFPlayer |
| UART RX | RX | DFPlayer |
| Taste rot | D11 | Farbmodul |
| Taste blau | D10 | Farbmodul |
| Taste grün | D12 | Farbmodul |
| Taste gelb | D7 | Farbmodul |
| Taste Play | A1 | Button-Brick |
| Taste Stop | A2 | Button-Brick |

**DFPlayer-Verkabelung** (Kabel am DFPlayer, Kerbe nach oben): Rot → VCC, Weiss → RX, Gelb → TX, Schwarz → GND; Lautsprecher Rot → SPK_1, Schwarz → SPK_2.

**NeoPixel-Streifen:** +5 V, Din (an D5), GND.

**Technischer Aufbau / Verkabelungs-Übersicht:**

![Technischer Aufbau](hardware/wiring/technischer-aufbau.png)

*(Platzhalter — die Folie „Technischer Aufbau" aus der Präsentation wird hier als `hardware/wiring/technischer-aufbau.png` ergänzt, sobald sie final ist.)*

### Gehäuse (lasergeschnitten)

Statt 3D-Druck werden zwei Gehäuse aus **3 mm Sperrholz lasergeschnitten**: ein vorderes „Cockpit"-Gehäuse für die Tasten und ein hinteres Gehäuse für das Display. Die Rundungen entstehen über Kerf-Bending (Biegeschnitte). Die Laser-Vorlage liegt in [`fabrication/`](fabrication/) (`Feed_me_Laser_Layout.ai`, `.pdf`, `.jpg`).

Die beiden Gehäuse sind mit einem **Gummischlauch** verbunden, der den LED-Streifen und die Kabel zwischen den Kästen führt. An beiden Enden des Schlauchs – je einer pro Gehäuse – sitzen **magnetische Steckverbinder**, sodass sich die beiden Kästen einfach zusammenstecken und wieder trennen lassen.

### Zusammenbau

1. **Vorderes „Cockpit"-Gehäuse (Eingaben).** Das 4-Tasten-Farbmodul und die zwei Button-Bricks (Play, Stop) ins lasergeschnittene vordere Gehäuse einsetzen und die Kabel nach innen führen.
2. **Hinteres Gehäuse (Ausgabe + Elektronik).** Arduino Nano ESP32 (auf dem Breakout-Shield), DFPlayer Mini mit Lautsprecher und das OLED-Display ins hintere Gehäuse setzen, sodass das Display durch die vordere Öffnung sichtbar ist.
3. **Die beiden Gehäuse verbinden.** Mit dem Gummischlauch verbinden und die magnetischen Steckverbinder an beiden Enden einstecken. Den NeoPixel-Streifen und die Tasten-Kabel durch den Schlauch führen, sodass der Streifen sichtbar vom Cockpit zum Tier läuft.
4. **Alles verkabeln** gemäss Pin-Tabelle und dem Diagramm „Technischer Aufbau" oben.
5. **Strom.** Den Nano an eine USB-C-Powerbank anschliessen. Beim Einschalten startet `main.py` das Spiel automatisch.

![Zusammenbau](docs/assets/images/assembly.jpg)

*(Platzhalter — Fotos vom Zusammenbau folgen.)*

### Code aufspielen

1. MicroPython-Firmware mit dem Arduino MicroPython Installer auf den Nano ESP32 aufspielen.
2. microSD-Karte mit den Tonspuren bespielen und in den DFPlayer stecken (Ordnerstruktur siehe Configuration).
3. Die Module `display.py`, `led.py`, `sound.py`, `buttons.py` sowie die Bibliotheken `mp_button`, `sh1106`, `dfplayer` ins Wurzelverzeichnis des Boards kopieren. (Die `dfplayer`-Library lässt sich auch per `mpremote mip install github:sebromero/micropython-dfplayer` installieren.)
4. Den Hauptablauf als `main.py` auf das Board kopieren – diese Datei startet beim Einschalten automatisch.
5. Betrieb ohne PC: Das Board per USB-C an eine Powerbank anschließen – das Spiel läuft dann selbstständig.

### Configuration

| Einstellung | Datei | Beschreibung |
|---|---|---|
| Taster-Polarität | `buttons.py` → `rest_state` | `True`, wenn Druck = LOW (Pull-Up); sonst `False` |
| Pin-Zuordnung | `buttons.py` | GPIO-Pins der sechs Taster |
| Spiel-Tempo | `main.py` | Pausen (`sleep_ms`) zwischen den Schritten |
| LED-Geschwindigkeit & Farben | `led.py` | `sleep_ms(150)` pro LED; Farbwerte |
| Lautstärke | `sound.py` → `player.volume` | 0–100 % |
| Tonspuren (SD-Karte) | DFPlayer | Ordner `01`: 001 rot, 002 blau, 003 grün, 004 gelb · Ordner `02`: 001 Danke, 002 Bäh |

---

## Code-Überblick

```
├── main.py       – Hauptspielablauf (Zustand, Runden, Tasten abfragen); startet beim Einschalten automatisch
├── display.py    – OLED-Display, Tier-Bitmaps, show_random_animal(), disappear()
├── led.py        – NeoPixel-Animationen, to_animal()/back_animal(), Farb-Funktionen
├── sound.py      – DFPlayer, play_sound_*()
└── buttons.py    – Taster über die mp_button-Library, *_pressed()
```

**Programmablauf.** Der Hauptablauf (`main.py`) hält mit einer Variable fest, ob das Spiel läuft, und fragt in einer Dauerschleife die Tasten ab. Läuft das Spiel, wird ein Tier gezeigt, eine zufällige Wunschfarbe gewählt und angesagt, und dann auf die richtige Farbtaste gewartet. Jede Farbtaste löst die passende Lichtanimation und den passenden Ton aus; stimmt die Farbe, geht es zum nächsten Tier.

**Die Module im Einzelnen:**
- **`display.py`** – enthält die vier Tiere als Bitmaps und zeichnet sie über `framebuf` (MONO_HLSB) auf das SH1106-OLED. `show_random_animal()` zeigt ein zufälliges Tier (nie zweimal dasselbe hintereinander), `disappear()` löscht den Bildschirm. Die Bitmaps wurden mit [image2cpp](https://javl.github.io/image2cpp/) erzeugt.
- **`led.py`** – steuert den NeoPixel-Streifen LED für LED an. `to_animal(color)` lässt das Licht zum Tier laufen, `back_animal(color)` wieder zurück; dazu je eine Funktion pro Farbe.
- **`sound.py`** – spielt über den DFPlayer die Tonspuren (Farbwünsche, „Danke", „Bäh").
- **`buttons.py`** – liest die sechs Taster über die `mp_button`-Library (entprellt). `update_all()` aktualisiert alle Taster, `*_pressed()` meldet einen frischen Druck (genau einmal pro Druck).

---

## Credits & Lizenz

- **Bibliotheken:** [`mp_button`](https://github.com/ubidefeo/MicroPython-Button) (ubidefeo), [`sh1106`](https://github.com/robert-hh/SH1106) (robert-hh), [`dfplayer`](https://github.com/sebromero/micropython-dfplayer) (S. Romero, OST-Kurs)
- **Tiergrafiken:** mit Google KI (Gemini) erzeugt, abgelegt unter `docs/assets/images/animals.jpg`
- **Töne:** mit Adobe Firefly (KI) erzeugt
- **Lizenz:** MIT (siehe `LICENSE.txt`)

---

## Feedback und Fragen

Interesse an diesem Projekt oder möchtest du dein eigenes bauen? Eröffne ein [Issue](../../issues) oder nimm Kontakt auf: giulia.breda@ost.ch / elias.benz@ost.ch
