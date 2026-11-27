# Tetrabot Journal

Project page: https://fabricate.hackclub.com/projects/907

Total time logged: 14h

---

## Made a base plate for my tetrabot
**November 9, 2026 · 1h**

Started working on my tetrabot. I created a base plate that I can mount my motors on. It's nothing complex, just a plate with holes for the motors. The robot will have 8 motors, so I'll have to design a motor driver for it. I'll start working on that in parallel.

![](https://fabricate.hackclub-assets.com/0ea9f273e61136c30afe4af3657d8d1b1f25330a7a1001c048f83b8f9af20cb2/image-png/image.png)

---

## New 3D Design
**November 11, 2026 · 4h 12m**

I made some changes and switched the motor I was using. I was planning on the MG996R, but now I'm using the MG90 because it's smaller and lighter. Since I changed the motor, I also had to change my 3D design, so I did just that.

![](https://fabricate.hackclub-assets.com/15b8bcdf70ecc324d3e696ef9228117afa817d2d9fa7b0d64684fe286cfab51c/image-png/Screenshot%202026-11-11%20133226.png)

I also designed brackets and legs.

![](https://fabricate.hackclub-assets.com/9e211cab94724799b32fba58ce9a3746cdd948c2ad045ab0e6bf73ea5964a3da/image-png/image.png)
![](https://fabricate.hackclub-assets.com/7aad51f7c1662fcb2305c5a78e42f89639391246ab1d4ac6eb3d12a5d32ca0ba/image-png/Screenshot%202026-11-11%20133640.png)

Now I'll start working on the PCB for the robot.

![](https://fabricate.hackclub-assets.com/1ab4a3bb3f3119c20fee5d2ccf7ed6bd41894306ee86543caeb195158517fbcd/image-png/Screenshot%202026-11-11%20133234.png)
![](https://fabricate.hackclub-assets.com/6972e8e281ae375e3565bdd02f6ce56b4e0db0e115e199931b1e421f5c27daed/image-png/Screenshot%202026-11-11%20133242.png)

---

## PCB Schematic
**November 16, 2026 · 30m**

After finishing the 3D design, I'm now working on the PCB. I want it to have built-in power distribution so I don't have to use another servo driver, and I'll be using an STM32 S3 board for this project. I've just started, so not much is done yet.

![](https://fabricate.hackclub-assets.com/3726a864f3c7bff97d5570e669ecc78909a88b5566402ef6f24ce1d432e15bb5/image-png/Screenshot%202026-11-11%20162742.png)

---

## PCB Schematic
**November 17, 2026 · 48m**

Did some more work on my PCB schematic. I wired all the servos to the STM32 and added a protection circuit in between. I learned about it while researching power delivery for the servos.

![](https://fabricate.hackclub-assets.com/b87313069dccff41fb24c47c0e31911ff64644a8811936b23a864379b56fb7d6/image-png/Screenshot%202026-11-17%20162811.png)

It's basically two resistors in series with one of them connected to ground. The first resistor is 220Ω and the other is 10KΩ. There's still a lot to do.

Progress so far:

![](https://fabricate.hackclub-assets.com/682e7fd7e509a477c73328e80d3c263f605cc5f8a1245e2ccbd541fc805dbed6/image-png/Screenshot%202026-11-17%20162832.png)

---

## PCB Schematic
**November 18, 2026 · 30m**

This time I worked on the power system a bit. The schematic is starting to get complex to navigate, at least for me. I'm using an INA219AXD chip to monitor battery levels.

![](https://fabricate.hackclub-assets.com/3123938ec6a9d04419cf747cb5afb3ae36d4cefc2ef639256e853f84a219ec1a/image-png/Screenshot%202026-11-18%20174607.png)

I also added a 2N7002 MOSFET, and that's it. I don't have free time to finish it in one go, so I have to do it in small chunks.

![](https://fabricate.hackclub-assets.com/fa33abad92ffa429ccc2b8074610bcdb29e1ed989872daf87a1ab86cd8186ddb/image-png/Screenshot%202026-11-18%20174621.png)

---

## PCB Redesign
**November 23, 2026 · 1h**

While creating the schematic I realised the ESP32-S3 would be overkill. Many of the GPIOs weren't being used and I'm also constrained by space, so I decided to change to the ESP32-S2 Mini, which is more appropriate for this project. I also added some capacitors to smooth out any voltage fluctuations.

![](https://fabricate.hackclub-assets.com/144340a423d18b2519c1dba9006626a2dceb9ddbb2f111c1fa0eed47a7a28154/image-png/image.png)

---

## PCB Schematic
**November 24, 2026 · 1h**

Finally finished my PCB schematic. It took forever.

![](https://fabricate.hackclub-assets.com/f47aeba2b7e5fbc9f7997dceb4ebb8dd4461aca7be4fb0c5555007bfeebe8198/image-png/image.png)

It looks very chaotic but it's not that complex. I added an option for the battery and sensing battery voltage, then some protection and power delivery. I might label the PCB later, but for now I'm done.

---

## PCB Routing
**November 24, 2026 · 4h**

I placed all the components on the PCB and tried a few layouts. This was the first time I designed a PCB this complex, and I took help from the internet and AI.

![](https://fabricate.hackclub-assets.com/95625295792b5a9c5dbe080d9c250681c803356600dc5aafa2e83555ad4469cb/image-png/Screenshot%202026-11-24%20174028.png)

It still took a while to finish. At last I added the 3D design and it was done. Now I just have to work on the firmware.

![](https://fabricate.hackclub-assets.com/f71f6de4658d3559eef9557659bed38c402f50297df712670dd5029d9c95cbf2/image-png/Screenshot%202026-11-24%20174154.png)
![](https://fabricate.hackclub-assets.com/47f79114601f59794639bc5314c9c604be3bb9da0410972d2e122208af3fc25b/image-png/Screenshot%202026-11-24%20174259.png)

---

## Firmware
**November 26, 2026 · 1h**

The test firmware is complete. I vibe coded this because I don't know how the robot will behave yet, so I can't write the real software for it. 

![](https://fabricate.hackclub-assets.com/09c817e469662b2939b987ca68cab23774016bed014026f436cf653e370005b2/image-png/image.png)

Then I compiled all the different manufacturing files and organised them in my repository, and my project is ready to ship.
