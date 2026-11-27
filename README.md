# Tetrabot

A 4 legged walking robot. 8 MG90S servos (a hip and a knee on each leg), run by an Arduino Uno and a PCA9685 servo driver. A Python desktop app talks to it over USB and shows a 3D model of what the robot is doing.

Usually spider robot like these have 3 motors per joint which make think complicated and expensive so i am trying to make an affordable and simpler version  and i know that it can not match the other robot in degree
of freedom due to lack of mobility  but it would be a fun experiment.

## What's in here

| File | What it is |
|---|---|
| `tetrabot_uno.ino` | Arduino sketch (servo control, gaits, battery + current readout) |
| `tetrabot_app.py` | Desktop app (buttons, sliders, 3D view) |
| `Circuit Diagram.png` / `tetrabot_uno_wiring.png` | Wiring diagram |
| `tetrabot_uno_bom.xlsx` | Parts list with links |

## PCB schematic
 
4 page KiCad ready schematic, Rev 1.2:
 
1. Battery input, reverse polarity protection (P-FET), fuse, switch
2. 5V logic buck, servo 5V buck, servo rail switch, INA219 current sense
3. ESP32-S2 Mini and the 8 servo outputs
4. OLED and IMU on I2C
| File | What it is |
|---|---|
| `tetrabot_schematic.pdf` | The schematic, all 4 pages |
| `tetrabot.net` | KiCad netlist (PCB Editor -> File -> Import -> Netlist) |
| `tetrabot_bom.csv` / `tetrabot_full_bom.xlsx` | Parts list |
| `src/main.cpp`, `platformio.ini` | ESP32-S2 firmware (PlatformIO) |
 
Main parts: ESP32-S2 Mini (LOLIN), AP63205 logic buck, Pololu D24V50F5 servo buck, AO4407A P-FETs, INA219 current monitor, 6A PTC fuse, XT30 battery connector.
 
Before ordering boards: check the S2 Mini footprint and pad numbers, the servo buck module pinout and the XT30 pad polarity.
 ![sd](Images/Screenshot 2026-11-24 161540.png)
 
---
# V2 - Arduino Uno + PCA9685 (no custom PCB)
 
Cheaper build with off the shelf boards. This is the version to build now.

## Circuit diagram
 
![wiring](tetrabot_uno_wiring.png)
 
Servo power goes battery -> fuse -> switch -> 5V 5A buck -> ACS712 -> PCA9685 V+. It never goes through the Uno. The Uno gets battery power on VIN and talks to the PC over USB.
 
| Uno pin | Goes to |
|---|---|
| 5V | PCA9685 VCC, ACS712 VCC |
| A4 (SDA) | PCA9685 SDA |
| A5 (SCL) | PCA9685 SCL |
| D8 | PCA9685 OE (HIGH = servos off) |
| A0 | battery divider (100k / 33k) |
| A1 | ACS712 OUT |
| VIN | battery + (after switch) |
| GND | common ground |
 
Servos plug into PCA9685 channels 0 to 7 in the order from the table above.
 
## Parts
 
Full list with links: `tetrabot_uno_bom.xlsx`
 
Arduino Uno R3, PCA9685 servo driver, 8x MG90S, 5V 5A buck, ACS712 20A, 2S Li-ion battery, 5A fuse, switch, 1000uF cap, 100k and 33k resistors.
 
## Setup
 
1. Set the buck converter to exactly 5.0V with a multimeter before plugging in the PCA9685.
2. Wire everything like the diagram.
3. In Arduino IDE install **Adafruit PWM Servo Driver Library**, open `tetrabot_uno.ino`, pick Arduino Uno and upload.
4. Install and run the app:
```
pip install pyserial
python tetrabot_app.py
```
 
5. Pick the COM port, press connect and wait about 2 seconds (the Uno resets when the app connects).
6. Test with the robot held in the air. Tick "servo power", move one slider at a time, then try the gait buttons.
The app also works with no robot plugged in. It just moves the 3D model.
 
## Serial commands
 
Plain text, one per line, 115200 baud.
 
| Command | What it does |
|---|---|
| `EN 1` / `EN 0` | servo power on / off |
| `S 3 120` | move servo 3 to 120 degrees |
| `P a0 a1 ... a7` | set all 8 servos |
| `G fwd 0.8` | gait (`stand`, `fwd`, `back`, `left`, `right`) at a speed in cycles per second |
| `PING` | keepalive (robot stops walking if the PC is quiet for 2.5s) |
 
The robot sends `T,...` lines 10 times a second: gait, servo power state, battery voltage, servo current and the 8 angles.
# 3D design
 
The robot body and legs, designed in CAD:
 
- **Body plate:** flat plate, about 70 x 110 mm, 3 mm thick, with a centre hole and a servo slot at each corner.
- **Hip servos:** 4 MG90S at the corners, horn pointing up.
- **Bracket (orange):** fixed to the hip horn, goes out and down to hold the knee shaft.
- **Leg blade:** a curved plate with a cutout for the knee servo. The servo and blade turn together around the shaft.
How it moves: the hip servo swings the whole leg around a vertical axis (forward and back). The knee servo rotates the blade around a horizontal axis, so the foot lifts and moves outward.
 
Put the CAD files and renders in a `3d/` folder (add the file names here).
 
The desktop app has a live 3D view built from the same shapes. Drag to rotate and use the wheel to zoom.
 
---

