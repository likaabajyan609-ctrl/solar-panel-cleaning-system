## Installation and Setup

This section explains how to connect the Raspberry Pi Pico 2, install MicroPython, open the source code in Thonny, and run the program on the microcontroller.

### Requirements

| Item | Notes |
|---|---|
| Raspberry Pi Pico 2 |
| Micro-USB cable | Must support data transfer. Charge-only cables will not work. |
| Computer | Windows, macOS or Linux, with internet access |
| [Thonny](https://thonny.org) | Free Python editor, version 4.1 or newer recommended |
| `main.py` | The program from this repository |

### 1. Get the source code

Download the repository as a ZIP file (Code → Download ZIP on GitHub) and extract it, or clone it:

```bash
git clone <https://github.com/likaabajyan609-ctrl/solar-panel-cleaning-system/tree/main>
```

The file used on the microcontroller is `main.py`.

### 2. Connect the Raspberry Pi Pico 2

1. Plug the small end of the USB cable into the Pico 2.
2. Plug the other end into a USB port on the computer.
3. Do not connect the servo or the other components yet. First confirm that the board itself is recognized. The sensors, LED and servo are connected later, following the wiring table below.

Pin assignment used by the program

| Component | Pico 2 pin | Physical pin |
|---|---|---|
| LDR A (reference sensor) | `GP26` (ADC0) | 31 |
| LDR B (sensor behind the dusty plastic) | `GP27` (ADC1) | 32 |
| Potentiometer (middle leg) | `GP28` (ADC2) | 34 |
| Push button | `GP13` | 17 |
| LED (through a 220 Ω resistor) | `GP14` | 19 |
| Servo signal | `GP15` | 20 |

> Power note: The servo is powered from `VBUS` (5 V), never from `3V3`. All components share the same `GND`. 

### 3. Install MicroPython (once per board)

MicroPython is the firmware that lets the Pico run Python code. A new board does not have it yet.

Option A: Install through Thonny (recommended)

Follow section 4 and use the 'Install or update MicroPython' button in step 5.

Option B: Install manually

1. Unplug the Pico from the computer.
2. Press and hold the BOOTSEL button on the board.
3. While holding the button, plug in the USB cable.
4. Release the button after about 2 seconds. The Pico appears as a USB drive named `RP2350`.
5. Download the latest `.uf2` file for the Raspberry Pi Pico 2 from [micropython.org/download](https://micropython.org/download/). Choose Pico 2 W only if the board has Wi-Fi.
6. Drag the `.uf2` file onto the `RP2350` drive.
7. After a few seconds the drive disappears and the Pico restarts automatically. This means the installation worked.

### 4. Configure Thonny

1. Download and install Thonny from [thonny.org](https://thonny.org).
2. Open Thonny and plug in the Pico 2 (without holding BOOTSEL).
3. Go to Tools → Options → Interpreter.
4. In the first drop-down list, select MicroPython (Raspberry Pi Pico).
5. If MicroPython is not installed yet, click Install or update MicroPython (UF2) at the bottom right of the window. Put the board in BOOTSEL mode (section 3, steps 1 to 4), select the Pico 2 variant, and click Install.
6. Leave the port on Try to detect port automatically and click OK.
7. The Shell panel at the bottom should show a MicroPython version message and a `>>>` prompt.

Connection test: type the following in the Shell and press Enter.

```python
print("Hello")
```

If the Shell replies `Hello`, Thonny and the Pico are communicating correctly.

### 5. Open the source code in Thonny

1. Select File → Open.
2. If Thonny asks where to open from, choose This computer.
3. Select `main.py` and click Open.
4. The code appears in the editor window.
5. Check that the pin numbers at the top of the file match the wiring (see the pin table above).

### 6. Run the program

Test run (from the computer)

1. Confirm that the bottom-right corner of Thonny shows MicroPython (Raspberry Pi Pico).
2. Click the green Run button (or press `F5`).
3. The Shell shows `Ready. Plastic clean? Press the button to calibrate.` followed by one line of readings per second.
4. Click the red Stop button (or press `Ctrl+C`) to stop the program.

In this mode the program runs from the computer. When the Pico is unplugged, the program is lost.

Permanent installation (runs automatically at power-up)**

1. Select File → Save as.
2. Choose Raspberry Pi Pico (not This computer).
3. Name the file exactly `main.py` and click OK.
4. Unplug the USB cable and plug it in again. MicroPython runs `main.py` automatically every time the board receives power.

### 7. First use and calibration

1. Turn on the lamp so that both light sensors are lit.
2. Make sure the plastic in front of LDR B is clean.
3. Press the button once. The Shell prints `Calibrated. clean_ratio = ...`.
4. Turn the potentiometer to set the dirtiness limit (5% to 50% of blocked light).
5. Sprinkle fine dust (for example flour) on the plastic to test the wiper.

> Calibrate again whenever the lamp or the sensors are moved, and only when the plastic is clean.

### Troubleshooting

| Problem | Solution |
|---|---|
| Thonny does not detect the Pico | Try a different USB cable (it may be charge-only) and another USB port. Then reselect the interpreter at the bottom right of Thonny. |
| The `RP2350` drive does not appear | Unplug the board, hold **BOOTSEL** *before* plugging in, and keep holding for about 2 seconds. |
| Shell shows nothing or an error | Click **Stop**, or use **Run → Stop/Restart backend**. |
| "Access denied" or "port busy" | Another program or another Thonny window is using the Pico. Close it. |
| The code runs but the parts do not react | Check the wiring and pin numbers against the table above. Test one component at a time. |
| The Pico restarts when the servo moves | The servo draws too much current from USB. Check the capacitors, or power the servo from a separate battery pack (about 4×AA) and connect its GND to the Pico's GND. |
| Loss is not close to 0% when the plastic is clean | Press the button to calibrate (lamp on, plastic clean). |
