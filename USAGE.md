# How to Use the Prototype

This guide explains how to operate the dust-detection and cleaning prototype after `main.py` has been saved on the Raspberry Pi Pico 2. If the program is not on the board yet, follow the [Installation and Setup guide](INSTALLATION.md) first.

## What the prototype does

The prototype compares two light sensors under the same lamp:

- **Sensor A (reference):** nothing in front of it, so it always sees the full light.
- **Sensor B (dust sensor):** sits behind a piece of clear plastic that represents the solar panel glass.

When dust lands on the plastic, Sensor B receives less light than Sensor A. The program calculates how much light is blocked (the *loss*). If the loss is higher than the limit you set, the LED turns on and the servo wiper cleans the plastic.

## The components and how to use them

| Component | What it does | What you do with it |
|---|---|---|
| **Potentiometer (knob)** | Sets the dirtiness limit, from 5% (very sensitive) to 50% (tolerant) of blocked light | Turn it to choose how dirty the plastic may get before cleaning starts |
| **Push button** | Calibrates the system: tells it that the plastic is clean right now | Press it once with the lamp on and the plastic clean |
| **LED** | Shows the state of the system | Watch it (see the table below) |
| **Servo with wiper arm** | Sweeps across the plastic to remove dust | Nothing. It moves by itself when needed. |
| **LDR A and LDR B** | Measure the light | Nothing. Keep both under the same lamp and do not cover them. |

### Turning the knob

- Turn it **toward the left** (minimum): the system is very sensitive and wipes at around 5% blocked light.
- Turn it **toward the right** (maximum): the system tolerates more dust and wipes only at around 50% blocked light.
- You can turn the knob at any time while the program is running. The new limit is used immediately.

### What the LED means

| LED | Meaning |
|---|---|
| **Off** | The plastic is clean enough, or the lamp is off or too dark to measure |
| **On (steady)** | The plastic is too dirty. A wipe is happening or about to happen. |
| **Blinking** | Three wipes did not clean the plastic. It needs to be cleaned by hand. |

## Quick start

1. **Set up the prototype.** Place both sensors close together under the same lamp. Make sure no shadow falls on either of them, and that the plastic is clean.
2. **Power the Pico.** Connect the USB cable (to a computer or a USB power adapter). The servo moves to its rest position and the LED is off.
3. **Turn the lamp on.**
4. **Calibrate.** Press the button once. The system now knows what "clean" looks like.
5. **Set the limit.** Turn the knob to the dirtiness level you want.
6. **Test it.** Sprinkle a little fine dust (for example flour) on the plastic in front of Sensor B. The LED turns on, the wiper sweeps, and the LED turns off when the plastic is clean again.

> **Important:** The calibration is **not saved** when the power is removed. Press the button again after every power-up, and also whenever you move the lamp or the sensors.

## What happens during a cleaning cycle

1. The LED turns on because the loss is above the limit.
2. The wiper sweeps across the plastic and returns to its rest position (about 1 second).
3. The system waits 3 seconds, then measures again.
4. If the plastic is clean enough, the LED turns off and the system returns to normal.
5. If it is still too dirty, steps 2 to 4 repeat, up to **3 wipes**.
6. If it is still dirty after 3 wipes, the LED **blinks**. Clean the plastic by hand. The blinking stops by itself once the plastic is clean, or when you press the button to calibrate again.

While the wiper moves and during the 3-second wait, the button does not respond. This lasts a few seconds for each wipe, so wait a moment before pressing it again.

## Seeing the measurements (optional)

If the Pico is connected to a computer with Thonny open, the **Shell** at the bottom prints one line per second:

```
A: 50000 B: 30000 loss: 39% limit: 20% tries: 1
```

| Value | Meaning |
|---|---|
| `A` | Reading of the reference sensor |
| `B` | Reading of the sensor behind the plastic |
| `loss` | Percentage of light blocked by dust |
| `limit` | The limit set with the knob |
| `tries` | Number of wipes done for the current dirt |

The message `lamp too dark` means the reference sensor does not receive enough light. Turn the lamp on or move it closer.

## Tips for good results

- Use **one steady lamp** (a desk lamp works better than a phone flashlight).
- Keep room shadows and moving objects away from the sensors.
- Calibrate **only with clean plastic**. If you calibrate while the plastic is dusty, the system treats the dust as normal and will not clean.
- Use **fine, dry dust** such as flour or talcum powder. Wet or sticky dirt will not come off with the soft wiper.
- Keep the wiper arm light and soft (for example felt or sponge) so it does not scratch the plastic.

## Troubleshooting

| Problem | Likely cause | What to do |
|---|---|---|
| The wiper moves even though the plastic is clean | Not calibrated, or the lamp or sensors were moved | Clean the plastic, turn the lamp on, and press the button |
| The wiper never moves, even with dust | The limit is too high, or the system was calibrated on dusty plastic | Turn the knob toward the left, or clean the plastic and calibrate again |
| The LED is always off | The lamp is off or too dark | Turn the lamp on and check the Shell for `lamp too dark` |
| The LED blinks | Three wipes did not clean the plastic | Clean the plastic by hand |
| The button seems to do nothing | The system is in a wipe or waiting period | Wait a few seconds and press again |
| The Pico restarts when the servo moves | The servo draws too much power from USB | Check the capacitors, or power the servo from a separate battery pack (connect its GND to the Pico GND) |
| Nothing happens at all | No power or a loose wire | Check the USB cable and the wiring table in the [Installation and Setup guide](INSTALLATION.md) |
