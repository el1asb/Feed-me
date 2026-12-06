# Feed me! 🐘🎨

A physical learning game for preschoolers: an animal appears on the screen and asks for food of a certain colour. The child presses the matching coloured button – a light strip visibly carries the "food colour" to the animal, and the animal says thank you (or "Yuck" if it was the wrong colour).

![The four animals in the game](docs/assets/images/animals.jpg)

▶️ **Demo video:** coming soon (will be filmed next week)

**Team:** [Giulia Breda](https://github.com/giuliaaa11), [Elias Benz](https://github.com/el1asb)  
**Course:** Physical Computing, OST – Autumn semester 2026

[Deutsche Version](README_DE.md)

---

## Table of Contents
- [Concept](#concept)
- [How to Play](#how-to-play)
- [Key Interactions](#key-interactions)
- [Requirements](#requirements)
- [Build](#build)
- [Code Overview](#code-overview)
- [Credits & License](#credits--license)
- [Feedback and Questions](#feedback-and-questions)

---

## Concept

**The idea.** "Feed me!" is a small game in which children feed animals with the right colour. On a small screen an animal appears (elephant, giraffe, lion or zebra) and asks, via sound, for food in a random colour. The child matches the colour by pressing the right one of four coloured buttons. A light strip visibly carries the chosen colour to the animal. If the colour is correct, the animal says thank you and disappears, and the next animal comes. If it is wrong, there is a "Yuck" and the child may try again.

**Target audience.** Preschoolers (approx. 3–6 years) who are learning and matching colours. The pace is deliberately slow and calm so that small children can follow along without stress.

**Why physical instead of an app?** Big, colourful buttons to press and a visible light movement speak to small children far more directly than a touchscreen. Grabbing and pressing instead of swiping, real buttons instead of a glass surface, and several children can stand in front of it together. There is no screen stress – the object invites you to try things out.

---

## How to Play

1. **Turn on the device.** The screen is blank, the game waits.
2. **Press Play.** After a short (child-friendly) pause the game starts.
3. **An animal appears.** A random animal is shown and stays for a moment so the child can take it in (never the same animal twice in a row).
4. **Colour request.** The animal says, via sound, which colour of food it wants.
5. **The child presses a colour button:**
   - **Wrong colour:** the light travels to the animal in that colour, a "Yuck" sounds, the light travels back – the child may try again.
   - **Right colour:** the light travels to the animal, the animal says "Thank you" and disappears.
6. **The next animal** appears, and it continues from step 4.
7. **Stop** can be pressed at any time: the animal disappears and the game pauses until Play is pressed again.

---

## Key Interactions

| What the child does | Component (input) | System response (output) |
|---|---|---|
| Press **Play** | Button (button brick) | Game starts, first animal appears |
| **Colour button** red / blue / green / yellow | 4-button colour module | Light strip carries the colour to the animal; **correct →** "Thank you" sound, animal disappears; **wrong →** "Yuck" sound |
| Press **Stop** | Button (button brick) | Animal disappears, game pauses |
| *(output)* show animal | OLED display | shows a random animal |
| *(output)* food colour | NeoPixel strip (20 LEDs) | light animation to / from the animal |
| *(output)* feedback | DFPlayer + speaker | colour request, "Thank you", "Yuck" |

### State diagram

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> ShowAnimal: Play pressed (short pause)

    ShowAnimal --> AskColour: show random animal + pause to take it in
    AskColour --> WaitForButton: pick random colour + announce by sound

    WaitForButton --> WrongColour: wrong colour button pressed
    WaitForButton --> RightColour: correct colour button pressed
    WaitForButton --> Idle: Stop pressed

    WrongColour --> WaitForButton: LED travels to animal → "Yuck" sound → LED travels back → try again

    RightColour --> ShowAnimal: LED travels to animal → "Thank you" sound → animal disappears → next animal
```

**Design decisions.** Deliberately slow pace (pauses between the steps) so small children are not overwhelmed. The colour is chosen at random, independently of the animal – it is about matching colours, not knowledge about the animal. No time pressure and no "game over": on a wrong colour you can always keep trying.

---

## Requirements

### Hardware (bill of materials)

| Component | Model / Type | Qty | Notes |
|---|---|---|---|
| Microcontroller | Arduino Nano ESP32 | 1 | |
| Breakout shield | Terminal / expansion shield for Nano ESP32 | 1 | Nano plugs onto it; screw terminals + JST connectors |
| Display | OLED SH1106, 128×64, I2C | 1 | shows the animals |
| LED strip | NeoPixel / WS2812, 20 LEDs | 1 | "food" light animation |
| Sound module | DFPlayer Mini + microSD | 1 | plays the sounds |
| Speaker | small (e.g. 3 W) | 1 | to SPK_1 / SPK_2 of the DFPlayer |
| Colour buttons | 4-button colour module | 1 | red / yellow / blue / green |
| Control buttons | Button brick (Button Switch, single) | 2 | Play and Stop |
| Housing | 3 mm plywood, laser-cut | 2 | front + rear housing (see Build) |
| Rubber tube | flexible tube | 1 | connects the two wooden housings, routes LED strip + cables |
| Magnetic connectors | magnetic plug/socket pair | 2 | at both ends of the rubber tube (one in each housing), so the boxes can be plugged together |
| Power | Power bank (USB-C) | 1 | for operation without a PC |
| Small parts | cables, jumper wires, solder / connectors | – | |

The bill of materials is also available as [`hardware/BOM.csv`](hardware/BOM.csv).

### Software
- **MicroPython** (firmware for the Arduino Nano ESP32)
- **Arduino MicroPython Installer** (to flash the firmware)
- **VS Code** with the MicroPython extension

### Libraries

| Library | Purpose | Source / Version |
|---|---|---|
| `mp_button` | debounced button handling | [ubidefeo/MicroPython-Button](https://github.com/ubidefeo/MicroPython-Button) (via the course) |
| `sh1106` | OLED display driver | [robert-hh/SH1106](https://github.com/robert-hh/SH1106) |
| `dfplayer` | DFPlayer Mini driver | [sebromero/micropython-dfplayer](https://github.com/sebromero/micropython-dfplayer) (OST course) |
| `neopixel` | LED strip | included in MicroPython |
| `framebuf`, `machine`, `time`, `random` | graphics, pins, time, randomness | included in MicroPython |

---

## Build

### Wiring

**Pin assignment (Arduino Nano ESP32):**

| Signal | Pin | Component |
|---|---|---|
| I2C SCL | D8 | OLED display |
| I2C SDA | D9 | OLED display |
| LED data | D5 | NeoPixel strip |
| UART TX | TX | DFPlayer |
| UART RX | RX | DFPlayer |
| Button red | D11 | Colour module |
| Button blue | D10 | Colour module |
| Button green | D12 | Colour module |
| Button yellow | D7 | Colour module |
| Button Play | A1 | Button brick |
| Button Stop | A2 | Button brick |

**DFPlayer wiring** (cable on the DFPlayer, notch up): Red → VCC, White → RX, Yellow → TX, Black → GND; speaker Red → SPK_1, Black → SPK_2.

**NeoPixel strip:** +5 V, Din (to D5), GND.

**Technical setup / wiring overview:**

![Technical setup diagram](hardware/wiring/technischer-aufbau.png)

*(Placeholder — the "Technischer Aufbau" diagram from the presentation will be added here as `hardware/wiring/technischer-aufbau.png` once it is finalised.)*

### Housing (laser-cut)

Instead of 3D printing, two housings are laser-cut from **3 mm plywood**: a front "cockpit" housing for the buttons and a rear housing for the display. The curves are created with kerf bending. The laser template is in [`fabrication/`](fabrication/) (`Feed_me_Laser_Layout.ai`, `.pdf`, `.jpg`).

The two housings are connected by a **rubber tube** that routes the LED strip and the cables between the boxes. At both ends of the tube – one in each housing – there are **magnetic connectors**, so the two boxes can be plugged together and separated easily.

### Assembly

1. **Front "cockpit" housing (inputs).** Mount the 4-button colour module and the two button bricks (Play, Stop) in the laser-cut front housing and route their cables inward.
2. **Rear housing (output + electronics).** Place the Arduino Nano ESP32 (on the breakout shield), the DFPlayer Mini with speaker and the OLED display in the rear housing, so the display shows through the front opening.
3. **Connect the two housings.** Join them with the rubber tube and plug in the magnetic connectors at both ends. Route the NeoPixel LED strip and the button cables through the tube, so the strip visibly leads from the cockpit to the animal.
4. **Wire everything** according to the pin table and the technical-setup diagram above.
5. **Power.** Connect the Nano to a USB-C power bank. On power-up, `main.py` starts the game automatically.

![Assembly](docs/assets/images/assembly.jpg)

*(Placeholder — assembly photos will follow.)*

### Uploading the code

1. Flash the MicroPython firmware onto the Nano ESP32 with the Arduino MicroPython Installer.
2. Put the sound files on a microSD card and insert it into the DFPlayer (folder structure see Configuration).
3. Copy the modules `display.py`, `led.py`, `sound.py`, `buttons.py` and the libraries `mp_button`, `sh1106`, `dfplayer` to the board's root directory. (The `dfplayer` library can also be installed with `mpremote mip install github:sebromero/micropython-dfplayer`.)
4. Copy the main program to the board as `main.py` – this file starts automatically on power-up.
5. Operation without a PC: connect the board to a power bank via USB-C – the game then runs on its own.

### Configuration

| Setting | File | Description |
|---|---|---|
| Button polarity | `buttons.py` → `rest_state` | `True` if press = LOW (pull-up); otherwise `False` |
| Pin assignment | `buttons.py` | GPIO pins of the six buttons |
| Game pace | `main.py` | pauses (`sleep_ms`) between the steps |
| LED speed & colours | `led.py` | `sleep_ms(150)` per LED; colour values |
| Volume | `sound.py` → `player.volume` | 0–100 % |
| Sound tracks (SD card) | DFPlayer | Folder `01`: 001 red, 002 blue, 003 green, 004 yellow · Folder `02`: 001 thank you, 002 yuck |

---

## Code Overview

```
├── main.py       – main game loop (state, rounds, button polling); starts automatically on power-up
├── display.py    – OLED display, animal bitmaps, show_random_animal(), disappear()
├── led.py        – NeoPixel animations, to_animal()/back_animal(), colour functions
├── sound.py      – DFPlayer, play_sound_*()
└── buttons.py    – buttons via the mp_button library, *_pressed()
```

**Program flow.** The main program (`main.py`) keeps a variable for whether the game is running and polls the buttons in a continuous loop. When the game runs, an animal is shown, a random requested colour is chosen and announced, and then it waits for the correct colour button. Each colour button triggers the matching light animation and sound; if the colour is correct, it moves on to the next animal.

**The modules in detail:**
- **`display.py`** – holds the four animals as bitmaps and draws them via `framebuf` (MONO_HLSB) on the SH1106 OLED. `show_random_animal()` shows a random animal (never the same one twice in a row), `disappear()` clears the screen. The bitmaps were created with [image2cpp](https://javl.github.io/image2cpp/).
- **`led.py`** – drives the NeoPixel strip LED by LED. `to_animal(color)` makes the light travel to the animal, `back_animal(color)` back again; plus one function per colour.
- **`sound.py`** – plays the sound tracks via the DFPlayer (colour requests, "Thank you", "Yuck").
- **`buttons.py`** – reads the six buttons via the `mp_button` library (debounced). `update_all()` refreshes all buttons, `*_pressed()` reports a fresh press (exactly once per press).

---

## Credits & License

- **Libraries:** [`mp_button`](https://github.com/ubidefeo/MicroPython-Button) (ubidefeo), [`sh1106`](https://github.com/robert-hh/SH1106) (robert-hh), [`dfplayer`](https://github.com/sebromero/micropython-dfplayer) (S. Romero, OST course)
- **Animal graphics:** created with Google AI (Gemini), stored at `docs/assets/images/animals.jpg`
- **Sounds:** created with Adobe Firefly (AI)
- **License:** MIT (see `LICENSE.txt`)

---

## Feedback and Questions

Interested in this project or want to build your own? Open an [issue](../../issues) or get in touch: giulia.breda@ost.ch / elias.benz@ost.ch
