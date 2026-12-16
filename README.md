# solar-panel-cleaning-system


# Solar Panel Cleaning System

## Project Overview
This project focuses on developing a low-cost, sensor-based solar panel cleaning prototype using a Raspberry Pi Pico 2.

The system monitors changes in light intensity to estimate dust accumulation on a simulated solar panel surface. When the detected reduction exceeds a predefined threshold, a servo-controlled mechanical wiper is activated.

## Objectives
- Detect simulated dust accumulation using light sensors.
- Activate cleaning only when a predefined threshold is exceeded.
- Explore an affordable, automated cleaning approach for smaller solar installations.

## Hardware
- Raspberry Pi Pico 2
- Breadboard
- Light-dependent resistors (LDRs)
- Servo motor
- Potentiometer
- Push button
- LED
- Jumper Wires
- Resistors

## Software and Tools
- MicroPython
- Thonny IDE
- Draw.io

## Project Structure
- `main.py` – Main MicroPython program.
- `workflow.png` – System workflow diagram.

## How It Works
1. The sensors measure light intensity.
2. The Pico 2 compares the measurements.
3. If the difference exceeds the selected threshold, the servo activates the wiper.
4. The sensors take another measurement to check for an improvement.

## Limitations
- The prototype focuses on simulated dust accumulation only.
- Light measurements are used as an indirect estimate of soiling.
- The system has not been evaluated on a full-scale solar installation.

## Installation
To see the steps for successfully installing MicroPython on the Raspberry Pi Pico 2
and saving `main.py` on the board, follow the
[Installation and Setup guide](INSTALLATION.md).

## Usage
After installing the program, before constructing the prototype yourself, follow the [User guide](USAGE.md) to learn about the
components and their function. Find the block scheme visualizing the program froq in [Flow.drawio.png](Flow.drawio.png)

## Build It Yourself
The [Build guide](BUILD.md) explains how to assemble the electronics and the
mechanical parts of the prototype.

## Simulation

No hardware? You can try the project online in the Wokwi simulator.
Follow the [Simulation guide](SIMULATION.md).
