# Simulating the Prototype Online (Wokwi)

This guide explains how to build and test the prototype in a free online simulator, without any physical parts. It is useful for trying the program before building the hardware, or for anyone who wants to explore the project without buying components.

- **Simulator:** [Wokwi](https://wokwi.com) (runs in the browser, no installation)
- **Simulation program:** [`main_wokwi.py`](main_wokwi.py)
- **Ready-made project:** [open in Wokwi](https://wokwi.com/projects/483542218730533889)

> To build the real prototype, see the [Build guide](BUILD.md). The real board uses [`main.py`](main.py), not the simulation program.

## What the simulation can and cannot do

| Can be tested | Cannot be tested |
|---|---|
| Wiring and pin numbers | Real dust, the plastic window and the physical wiper contact |
| The full program logic: calibration, loss, limit, 3 wipes, blinking LED | Real LDR noise and real lamp behavior |
| The servo movement (visible on screen) | Power problems of the servo (no capacitors are needed) |

Dust is simulated by lowering the light value of one sensor with a slider.

## Difference from the real board

Wokwi's light sensor is a module with a built-in 10 kΩ resistor, and it gives **lower** readings in brighter light. The real circuit gives **higher** readings in brighter light. For this reason, `main_wokwi.py` contains the setting:

```python
INVERT_LDR = True
```

This flips the readings so the rest of the program works the same way. On the real board, use `main.py` (or set this to `False`).

## Step 1: Create the project

1. Go to [wokwi.com](https://wokwi.com). You can run projects without an account, but you need a free account to save them.
2. Click **New Project**, then choose **Raspberry Pi Pico 2** with **MicroPython**. If only the Raspberry Pi Pico is offered for MicroPython, choose it and replace the board with *Raspberry Pi Pico 2* using the blue **+** button.
3. The project has two files: `main.py` (the code) and `diagram.json` (the circuit).

## Step 2: Add the parts

Click the blue **+** button (Add a new part) and add:

| Part | Quantity | Note |
|---|---|---|
| Photoresistor Sensor (LDR module) | 2 | One is the reference (A), the other is behind the dusty plastic (B) |
| Potentiometer | 1 | The dirtiness limit knob |
| Pushbutton | 1 | Calibration |
| LED | 1 | Status indicator |
| Resistor | 1 | Set its value to **220** (ohms) |
| Servo | 1 | The wiper |

No breadboard and no capacitors are needed in the simulation.

## Step 3: Wire the circuit

Click a pin of one part, then click the pin of the other part to draw a wire. Hover over a pin to see its name.

| From | To |
|---|---|
| LDR A `VCC` | Pico `3V3` |
| LDR A `GND` | Pico `GND` |
| LDR A `AO` | Pico `GP26` |
| LDR B `VCC` | Pico `3V3` |
| LDR B `GND` | Pico `GND` |
| LDR B `AO` | Pico `GP27` |
| Potentiometer `VCC` | Pico `3V3` |
| Potentiometer `GND` | Pico `GND` |
| Potentiometer `SIG` | Pico `GP28` |
| Pushbutton, left pin on top (`1.l`) | Pico `GP13` |
| Pushbutton, left pin on the bottom (`2.l`) | Pico `GND` |
| Pico `GP14` | Resistor, one end |
| Resistor, other end | LED anode (`A`) |
| LED cathode (`C`) | Pico `GND` |
| Servo `PWM` | Pico `GP15` |
| Servo `V+` | Pico `VBUS` |
| Servo `GND` | Pico `GND` |

Notes:
- Leave the `DO` pins of the LDR modules unconnected. Only `AO` is used.
- The two button pins must be on opposite sides of the switch (top and bottom).
- Any of the Pico's `GND` pins can be used.

## Step 4: Load the program

1. Open the `main.py` tab in Wokwi and delete its content.
2. Open [`main_wokwi.py`](main_wokwi.py) from this repository, copy all of it, and paste it into Wokwi's `main.py`.

## Step 5: Run and test

Click the green **Play** button. The console shows `Ready. Plastic clean? Press the button to calibrate.`, then one line of readings per second.

Click each LDR module to set its light level (`lux`). Start with both at **400**.

**Test 1: Calibration**
With both sensors at 400 lux, click the pushbutton once to save the clean state of the panel.

**Test 2: Dust is detected and wiped**
1. Keep sensor A at 400 and lower sensor B to about **100 lux** (the "dust").
2. The loss rises to about 30%. With the knob in the middle, the limit is about 27%.
3. The LED turns on and the servo arm sweeps.
4. Within the 3-second wait after the wipe, set sensor B back to **400** (the "cleaned plastic").
5. The loss drops, the LED turns off, and `tries` returns to 0.

**Test 3: The wipe does not work**
1. Lower sensor B to 100 lux and leave it there.
2. The servo wipes 3 times (`tries` goes to 1, 2, 3).
3. The LED then **blinks**, meaning "clean by hand".
4. Set sensor B back to 400, and the blinking stops.

**Test 4: The knob**
Turn the knob down to lower the limit (smaller dust amounts trigger a wipe), or up to raise it.

The loss values are approximate, because the sensor does not respond linearly to light. If 100 lux does not cross the limit, lower the lux further or turn the knob down.

## Step 6: Save and share

1. Click **Save** (login required) and give the project a name.
2. Click **Share** to get the link, and add it at the top of this file.

## Troubleshooting

| Problem | What to try |
|---|---|
| Nothing prints | Check that the code is in `main.py`, then press Stop and Play again |
| The loss is large even with both sensors at the same lux | Click the button to calibrate. Check that `INVERT_LDR = True`. |
| The loss goes down when sensor B gets darker | The inversion is missing. Use `main_wokwi.py`. |
| The button does nothing | Check that its two wired pins are on opposite sides, and hold the click a little longer |
| The servo does not move | Check `PWM` on `GP15` and `V+` on `VBUS`. If it still fails, try `VSYS` for `V+`. |
| The LED never lights | Check the anode and cathode direction and the resistor |
