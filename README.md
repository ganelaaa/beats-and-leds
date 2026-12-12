# Beats and LEDs

An interactive music and light learning tool: a 12 key cardboard piano with copper tape keys that plays real piano notes in Python and lights up an 8x8x8 LED cube in real time.

## How It Works

1. A player holds the Earth clip and touches a copper tape key, closing a circuit through their body.
2. The Makey Makey detects the closed circuit and sends a key press to the laptop.
3. `beat_cube.py` plays that key's piano note, shows the note name, and lights an on screen 8x8x8 cube in the note's color (cool colors for low notes, warm for high).
4. Higher notes play louder. The LED cube's built in microphone hears the sound and its lights rise higher for louder notes, so the lights climb with the melody.
5. Every 3 seconds the code counts beats:
   * more than 12: **party mode** with a sparkle sound
   * more than 3: **slow lights**
   * otherwise: **lights off**

## Hardware

* Makey Makey (v1.30) with alligator clips
* Cardboard piano: 7 white and 5 black keys covered in copper tape
* iCubeSmart 3D8S V2 8x8x8 LED cube (run in its built in Audio mode)
* Laptop with Python 3

## Setup

1. Install the library:
   ```
   python3 -m pip install pygame-ce
   ```
2. **LED cube:** plug its wall charger into the Power input, set the SW1 switch to Audio, then press RESET.
3. **Makey Makey:** plug it into the laptop and clip Earth. Leave any backpack boards off.
4. Run the program from this folder and click inside its window:
   ```
   python3 beat_cube.py
   ```

## Key Map

| Piano key | Note | Makey Makey input |
|---|---|---|
| White 1 | C | Left |
| Black 1 | C# | Down |
| White 2 | D | Up |
| Black 2 | D# | Right |
| White 3 | E | Space |
| White 4 | F | Click |
| Black 3 | F# | W |
| White 5 | G | A |
| Black 4 | G# | S |
| White 6 | A | D |
| Black 5 | A# | F |
| White 7 | B | G |

## Files

* `beat_cube.py`: the program
* `key_C.wav` through `key_B.wav`: the 12 piano notes (made from Scratch's "A Elec Piano" sample)
* `sparkle.wav`: the party mode sound
