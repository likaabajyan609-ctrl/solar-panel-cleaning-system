# Building the Prototype

This guide explains how to build the dust-detection and cleaning prototype yourself, from the parts list to the first test. Allow about 2 to 3 hours. No soldering is needed.

Software steps (installing MicroPython, running the code) are in the [Installation and Setup guide](INSTALLATION.md). How to operate the finished prototype is in the [User guide](USAGE.md).

## How the prototype is built

A small box has a lid with two openings side by side, each with a light sensor (LDR) underneath:

- **Opening A (reference):** left open, so the sensor always sees the full light.
- **Opening B (dust sensor):** covered with a piece of clear plastic, which represents the solar panel glass. Dust lands on this plastic.
- A **servo with a soft wiper arm** is mounted next to opening B. When it swings, the arm sweeps across the plastic.
- A **lamp** above the box lights both openings equally.

```
        lamp
          |
   ┌──────┴──────────────────────┐
   │  [ A ]   [ B + plastic ]  ⟲ │   ← lid (top view): servo with wiper arm next to B
   └─────────────────────────────┘
      LDR A      LDR B             ← sensors inside the box, facing up
```

## 1. Parts and materials

### Electronics

| Part | Quantity | Notes |
|---|---|---|
| Raspberry Pi Pico 2 (with headers) | 1 | Plus a micro-USB data cable |
| Breadboard | 1 | Full size recommended |
| LDR (photoresistor) | 2 | Ideally the same type |
| 10 kΩ resistor | 2 | One for each LDR |
| Potentiometer, 10 kΩ | 1 | The dirtiness limit knob |
| Push button (4-pin) | 1 | Calibration |
| LED | 1 | Status indicator |
| 220 Ω resistor | 1 | For the LED |
| Servo (for example SG90) | 1 | Moves the wiper |
| Electrolytic capacitor, 470–1000 µF | 1 | Across the servo power |
| Ceramic capacitor, 100 nF | 1 | Across the servo power |
| Jumper wires (male-to-male) | about 20 | |

### Mechanical parts

| Item | Use |
|---|---|
| Small cardboard box (about 15 × 10 × 8 cm) | Body of the prototype |
| Clear plastic sheet (for example a transparent folder) | The "panel glass" |
| Light stick or thin cardboard strip (about 8 to 10 cm) | Wiper arm |
| Felt or thin sponge | Soft wiping surface |
| Tape, glue, scissors, craft knife | Assembly |
| Desk lamp | Steady light source |
| Flour or talcum powder | Test dust |

## 2. Build the electronics

Wire and test one part at a time. If something stops working, you will know which part to check.

### Pin assignment

| Component | Pico 2 pin | Physical pin |
|---|---|---|
| LDR A (reference) | `GP26` (ADC0) | 31 |
| LDR B (behind plastic) | `GP27` (ADC1) | 32 |
| Potentiometer (middle leg) | `GP28` (ADC2) | 34 |
| Push button | `GP13` | 17 |
| LED (through 220 Ω) | `GP14` | 19 |
| Servo signal | `GP15` | 20 |
| 3.3 V rail | `3V3(OUT)` | 36 |
| 5 V (servo only) | `VBUS` | 40 |
| Ground | any `GND` | for example 38 |

All parts share the same ground.

### Step 1: Power rails

Connect `3V3(OUT)` to one rail of the breadboard and `GND` to the other.

### Step 2: The two light sensors

Each LDR forms a voltage divider with a 10 kΩ resistor:

```
3V3 ── LDR ──┬── 10 kΩ ── GND
             │
             └── to the Pico pin (GP26 for A, GP27 for B)
```

Build one divider for LDR A and one for LDR B.

**Test:** run the test program for the LDRs (section 4). Covering a sensor with your hand should make its number change clearly.

### Step 3: Potentiometer

Connect the outer legs to `3V3` and `GND`, and the middle leg to `GP28`.

### Step 4: Push button

Connect one leg to `GP13` and the diagonal leg to `GND`. No resistor is needed, because the program uses the Pico's internal pull-up resistor.

### Step 5: LED

Connect `GP14` to the 220 Ω resistor, then to the **long leg** of the LED. Connect the short leg to `GND`.

### Step 6: Servo and capacitors (last)

| Servo wire | Connect to |
|---|---|
| Brown or black | `GND` |
| Red | `VBUS` (5 V) |
| Orange or yellow | `GP15` |

Place both capacitors between the servo's 5 V and `GND`, as close to the servo as possible: the 470–1000 µF electrolytic one and the 100 nF ceramic one.

> **Warning:** The electrolytic capacitor is polarized. The **longer leg is `+`** (to 5 V) and the **striped side is `−`** (to `GND`). Connecting it backwards can damage it.
>
> **Never power the servo from the `3V3` pin.** It needs 5 V from `VBUS`.

## 3. Build the mechanics

### Step 1: Prepare the lid

1. Cut **two square openings**, about 2 × 2 cm each, side by side in the lid, about 4 cm apart.
2. Cover **opening B** with the clear plastic. Tape it flat on the outside, so the surface is smooth and dust can land on it.
3. Leave **opening A** open.

### Step 2: Place the sensors

1. Fix each LDR **inside the box, directly under its opening**, facing up.
2. Both LDRs must be at the **same distance** from their openings, so they receive the same amount of light.
3. Use the jumper wires to connect them to the breadboard, and place the breadboard and Pico inside or beside the box.

### Step 3: Mount the servo and wiper

1. Fix the servo to the lid next to opening B, with the shaft pointing **up**, so the arm swings flat over the lid.
2. Make the arm: a stick or cardboard strip, long enough to cross the whole plastic window.
3. Glue a strip of **felt or thin sponge** under the arm, so it touches the plastic lightly and does not scratch it.
4. **Attach the arm at the rest position:** first run the servo test (section 4) so the servo moves to `0°`, then fit the servo horn with the arm pointing **away** from the plastic.
5. The arm's swing must pass over the **whole plastic window of B**, but **not over opening A**. If it does, move opening A farther away from the servo.

### Step 4: Set up the lamp

Place the desk lamp **above the box**, so the light falls equally on both openings. Keep it steady during all tests.

## 4. Test each part separately

Copy each short program into Thonny and run it. They are only for testing and are not part of the final program.

**Light sensors and knob** (turn the knob, cover the sensors):

```python
from machine import ADC
import time

ldr_a = ADC(26)
ldr_b = ADC(27)
knob = ADC(28)

while True:
    print("A:", ldr_a.read_u16(), "B:", ldr_b.read_u16(), "knob:", knob.read_u16())
    time.sleep(0.5)
```

Expected: the numbers change between about `0` and `65535` when you cover a sensor or turn the knob.

**Button** (press it):

```python
from machine import Pin
import time

button = Pin(13, Pin.IN, Pin.PULL_UP)

while True:
    print("button:", button.value())   # 1 = released, 0 = pressed
    time.sleep(0.2)
```

**LED:**

```python
from machine import Pin, PWM
import time

led = PWM(Pin(14))
led.freq(1000)

for duty in range(0, 65536, 2048):
    led.duty_u16(duty)
    time.sleep(0.1)
led.duty_u16(0)
```

Expected: the LED slowly gets brighter, then turns off.

**Servo:**

```python
from machine import Pin, PWM
import time

servo = PWM(Pin(15))
servo.freq(50)

def set_angle(angle):
    servo.duty_ns(int(1_000_000 + angle / 180 * 1_000_000))

set_angle(0)
time.sleep(1)
set_angle(150)
time.sleep(1)
set_angle(0)
```

Expected: the arm moves to one side, then to the other, then back. If the Pico restarts when the servo moves, see the troubleshooting table below.

## 5. Final assembly and first run

1. Check that every wire is firmly in place and the capacitor is the right way round.
2. Save `main.py` on the Pico (see the [Installation and Setup guide](INSTALLATION.md)).
3. Turn on the lamp and make sure the plastic is **clean**.
4. Press the button to calibrate.
5. Sprinkle a little flour on the plastic over opening B.
6. Check that the LED turns on, the wiper sweeps, and the LED turns off when the plastic is clean.

If the wiper does not clean well, adjust these:

- **Arm height or felt thickness:** it should touch the plastic lightly.
- **`WIPE_ANGLE` in `main.py`:** how far the arm sweeps.
- **Dust amount:** start with a very thin layer.

## 6. Tips

- Keep the powder away from the electronics. Cover the breadboard or keep it inside the box.
- Test the wiper **before** gluing everything permanently. It is the part most likely to need adjustment.
- Use the same type of LDR for both sensors.
- Fix the lamp and the box in place, because moving them changes the readings and requires a new calibration.

## 7. Troubleshooting

| Problem | What to check |
|---|---|
| A sensor value does not change | Check the voltage divider wiring (3V3, LDR, 10 kΩ, GND, and the pin at the junction) |
| Sensor values are very different when both are clean | Normal to a small degree. Press the button to calibrate. If the difference is huge, check that both sensors are the same distance from their openings and under the same light. |
| The knob changes nothing | The middle leg must be on `GP28`, and the outer legs on `3V3` and `GND` |
| The button always reads `0` | The wrong leg of the button is used. Try the diagonal leg. |
| The LED never lights | Check the LED direction (long leg towards the resistor and `GP14`) |
| The servo jitters or the Pico restarts | Check the capacitors, make sure the servo is powered from `VBUS`, and share the ground. If it persists, use a separate battery pack (about 4×AA) for the servo and connect its `GND` to the Pico `GND`. |
| The wiper hits the sensors or the box | Reduce `WIPE_ANGLE` or move the servo |
| The wiper leaves the dust in place | Use a softer, slightly thicker felt, or make the dust layer thinner |
