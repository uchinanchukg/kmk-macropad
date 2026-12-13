# KMK Macropad

Firmware for a DIY 20-key macropad (4 columns × 5 rows) with two rotary encoders and an 8-LED RGB strip. It runs [KMK](https://github.com/KMKfw/kmk_firmware) on CircuitPython on a Raspberry Pi Pico (RP2040).

Each layer has its own LED colour, animation, speed and brightness, so you can tell which layer is active at a glance.

## Build notes
This build is based on the macropad by [tinyboatproductions on Instructables](https://www.instructables.com/member/tinyboatproductions/instructables), with my own changes:

- **Handwired.** There is no PCB. The keys, diodes and encoders are wired point to point.
- **Two rotary encoders.** I tried four encoders with four rows of keys. I settled on two encoders and the 4 × 5 key grid, which is what this firmware targets.
- **Per-layer lighting and layers.** The four layers (Windows, number pad, navigation, macOS), their key assignments and the per-layer LED colours and animations are my own.

## Hardware

| Part | Pins |
|---|---|
| Columns | GP27, GP26, GP22, GP21 |
| Rows | GP7, GP9, GP10, GP11, GP12 |
| Diodes | COL2ROW |
| Encoder 1: screen brightness (navigation layer: Up / Down) | GP17, GP16 |
| Encoder 2: volume (navigation layer: Alt+Left / Alt+Right) | GP19, GP18 |
| RGB strip (8 × WS2812, GRB) | GP28 |

## Layers

The top row on every layer switches layers: `Layer 0`, `Layer 1`, `Layer 2`, `Layer 3`.

| Layer | Use | LEDs |
|---|---|---|
| 0 | Windows shortcuts | purple, breathing |
| 1 | Number pad | blue, breathing |
| 2 | Navigation | green, knight |
| 3 | macOS shortcuts | rainbow |

### Layer 0: Windows

| | | | |
|---|---|---|---|
| Esc | Ctrl+1 | Ctrl+2 | Win+Shift+S |
| Redo | Backspace | Delete | Enter |
| Undo | Cut | Copy | Paste |
| Alt+Tab | Win+Shift+Left | Mic mute (Win+Alt+K) | Mute |

### Layer 1: Number pad

| | | | |
|---|---|---|---|
| / | 7 | 8 | 9 |
| * | 4 | 5 | 6 |
| + | 1 | 2 | 3 |
| - | 0 | . | Enter |

### Layer 2: Navigation

| | | | |
|---|---|---|---|
| Esc | Home | Home | End |
| Scroll up | Page Up | Up | Page Down |
| Scroll down | Left | Down | Right |
| Alt+Tab | Win+Shift+Left | Mic mute (Win+Alt+K) | Mute |

### Layer 3: macOS

| | | | |
|---|---|---|---|
| Esc | Ctrl+Up (Mission Control) | Ctrl+Down (App windows) | Cmd+Shift+S |
| Redo | Backspace | Delete | Enter |
| Undo | Cut | Copy | Paste |
| Cmd+Tab | Cmd+Shift+Left | Teams mic mute (Cmd+Shift+M) | Mute |

## Setup

1. Install [CircuitPython](https://circuitpython.org/board/raspberry_pi_pico/) on the Pico. This build was used with CircuitPython 9.2.4.
2. Copy the `kmk` folder from [KMK](https://github.com/KMKfw/kmk_firmware) to the root of the `CIRCUITPY` drive.
3. Copy `code.py` and `neopixel.py` from this repo to the root of the drive. The board restarts and runs `code.py`.

`neopixel.py` is the LED driver (version 6.3.15) from the [Adafruit CircuitPython Bundle](https://circuitpython.org/libraries), included here under its MIT license.

## Changing the LEDs

Edit `LAYER_RGB` in `code.py`. Each entry is `(hue, animation mode, speed, brightness)`:

- **Hue (0-255):** 0 red, 85 green, 127 teal, 170 blue, 230 purple.
- **Modes:** `STATIC`, `BREATHING`, `RAINBOW`, `BREATHING_RAINBOW`, `KNIGHT`, `SWIRL`.
- **Speed:** higher is faster, up to 10. Decimals such as 0.5 run slower than 1.
- **Brightness (0-255):** in breathing modes this is the peak of each pulse.

The settings in `RGB(...)` are what the LEDs show at power-on, so keep them matching layer 0.

The firmware in this repo is licensed under the MIT License (see `LICENSE`). `neopixel.py` keeps its own MIT license from Adafruit.
