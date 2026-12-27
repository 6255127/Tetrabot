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
 

 <img width="637" height="472" alt="Screenshot 2026-11-26 134826" src="https://github.com/user-attachments/assets/239242b2-2512-44cf-a9f2-089c6ea80879" />
<img width="697" height="504" alt="Screenshot 2026-11-26 134815" src="https://github.com/user-attachments/assets/5a1a67fa-39d8-4028-97ea-27db3afc312a" />
<img width="924" height="630" alt="Screenshot 2026-11-26 134734" src="https://github.com/user-attachments/assets/7d443870-28cc-4bbf-8df4-81e108ade3ca" />
<img width="1338" height="839" alt="Screenshot 2026-11-24 161540" src="https://github.com/user-attachments/assets/df6fedc3-f0e5-4789-9354-e0a24de63cda" />

 
---
# V2 - Arduino Uno + PCA9685 (no custom PCB)
 
Cheaper build with off the shelf boards. This is the version to build now.

## Circuit diagram
 
<img width="1187" height="743" alt="Screenshot 2026-11-27 124252" src="https://github.com/user-attachments/assets/8550c3e7-3207-4600-a995-074cd6d7f71c" />

 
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
6. Test with the robot held in the air. Tick "servo power", move one slider at a time, then try the gait buttons. Hip sliders up: the foot goes to the front. Knee sliders up: the foot goes out and up. If one goes the wrong way, change its number in `FLIP` in the sketch.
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

<img width="480" height="544" alt="Screenshot 2026-11-11 133651" src="https://github.com/user-attachments/assets/bc0ace3f-1983-4969-8e6d-9d109fa9a4f4" />
<img width="591" height="595" alt="Screenshot 2026-11-11 133640" src="https://github.com/user-attachments/assets/7d74b80c-7e87-4cb1-8d3c-1377bc2df53f" />
<img width="778" height="459" alt="Screenshot 2026-11-11 133242" src="https://github.com/user-attachments/assets/b6d11378-d33b-4af8-9933-f2db6f33510f" />
<img width="590" height="781" alt="Screenshot 2026-11-11 133234" src="https://github.com/user-attachments/assets/5f30b4ce-e0c1-4c1d-80f2-2580c4c30a99" />
<img width="1249" height="816" alt="Screenshot 2026-11-11 133226" src="https://github.com/user-attachments/assets/c5ef6d8e-df0a-4abc-84e8-3d3fa0789d97" />

 
The desktop app has a live 3D view built from the same shapes. Drag to rotate and use the wheel to zoom.
 
---

