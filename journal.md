---
title: "Tetrabot"
github: "https://github.com/6255127/Tetrabot"
description: "A walking robot with 4 legs."
created_at: "2026-11-01"
total_time: "17h 12m"
---

# Tetrabot Journal

Project page: https://fabricate.hackclub.com/projects/907

Total time logged: 14h

---

# Made a base plate for my tetrabot
**November 9, 2026 · 1h**

Started working on my tetrabot. I created a base plate that I can mount my motors on. It's nothing complex, just a plate with holes for the motors. The robot will have 8 motors, so I'll have to design a motor driver for it. I'll start working on that in parallel.

![](https://fabricate.hackclub-assets.com/0ea9f273e61136c30afe4af3657d8d1b1f25330a7a1001c048f83b8f9af20cb2/image-png/image.png)

---

# New 3D Design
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

# PCB Schematic
**November 16, 2026 · 30m**

After finishing the 3D design, I'm now working on the PCB. I want it to have built-in power distribution so I don't have to use another servo driver, and I'll be using an STM32 S3 board for this project. I've just started, so not much is done yet.

![](https://fabricate.hackclub-assets.com/3726a864f3c7bff97d5570e669ecc78909a88b5566402ef6f24ce1d432e15bb5/image-png/Screenshot%202026-11-11%20162742.png)

---

# PCB Schematic
**November 17, 2026 · 48m**

Did some more work on my PCB schematic. I wired all the servos to the STM32 and added a protection circuit in between. I learned about it while researching power delivery for the servos.

![](https://fabricate.hackclub-assets.com/b87313069dccff41fb24c47c0e31911ff64644a8811936b23a864379b56fb7d6/image-png/Screenshot%202026-11-17%20162811.png)

It's basically two resistors in series with one of them connected to ground. The first resistor is 220Ω and the other is 10KΩ. There's still a lot to do.

Progress so far:

![](https://fabricate.hackclub-assets.com/682e7fd7e509a477c73328e80d3c263f605cc5f8a1245e2ccbd541fc805dbed6/image-png/Screenshot%202026-11-17%20162832.png)

---

# PCB Schematic
**November 18, 2026 · 30m**

This time I worked on the power system a bit. The schematic is starting to get complex to navigate, at least for me. I'm using an INA219AXD chip to monitor battery levels.

![](https://fabricate.hackclub-assets.com/3123938ec6a9d04419cf747cb5afb3ae36d4cefc2ef639256e853f84a219ec1a/image-png/Screenshot%202026-11-18%20174607.png)

I also added a 2N7002 MOSFET, and that's it. I don't have free time to finish it in one go, so I have to do it in small chunks.

![](https://fabricate.hackclub-assets.com/fa33abad92ffa429ccc2b8074610bcdb29e1ed989872daf87a1ab86cd8186ddb/image-png/Screenshot%202026-11-18%20174621.png)

---

# PCB Redesign
**November 23, 2026 · 1h**

While creating the schematic I realised the ESP32-S3 would be overkill. Many of the GPIOs weren't being used and I'm also constrained by space, so I decided to change to the ESP32-S2 Mini, which is more appropriate for this project. I also added some capacitors to smooth out any voltage fluctuations.

![](https://fabricate.hackclub-assets.com/144340a423d18b2519c1dba9006626a2dceb9ddbb2f111c1fa0eed47a7a28154/image-png/image.png)

---

# PCB Schematic
**November 24, 2026 · 1h**

Finally finished my PCB schematic. It took forever.

![](https://fabricate.hackclub-assets.com/f47aeba2b7e5fbc9f7997dceb4ebb8dd4461aca7be4fb0c5555007bfeebe8198/image-png/image.png)

It looks very chaotic but it's not that complex. I added an option for the battery and sensing battery voltage, then some protection and power delivery. I might label the PCB later, but for now I'm done.

---

# PCB Routing
**November 24, 2026 · 4h**

I placed all the components on the PCB and tried a few layouts. This was the first time I designed a PCB this complex, and I took help from the internet and AI.

![](https://fabricate.hackclub-assets.com/95625295792b5a9c5dbe080d9c250681c803356600dc5aafa2e83555ad4469cb/image-png/Screenshot%202026-11-24%20174028.png)

It still took a while to finish. At last I added the 3D design and it was done. Now I just have to work on the firmware.

![](https://fabricate.hackclub-assets.com/f71f6de4658d3559eef9557659bed38c402f50297df712670dd5029d9c95cbf2/image-png/Screenshot%202026-11-24%20174154.png)
![](https://fabricate.hackclub-assets.com/47f79114601f59794639bc5314c9c604be3bb9da0410972d2e122208af3fc25b/image-png/Screenshot%202026-11-24%20174259.png)

---

# Firmware
**November 26, 2026 · 1h**

The test firmware is complete. I vibe coded this because I don't know how the robot will behave yet, so I can't write the real software for it. 

![](https://fabricate.hackclub-assets.com/09c817e469662b2939b987ca68cab23774016bed014026f436cf653e370005b2/image-png/image.png)

Then I compiled all the different manufacturing files and organised them in my repository, and my project is ready to ship.

# November 9, 2026: Made a base plate for my tetrabot
<!-- fabricate:entry 2487 -->

Started working on my tetrabod, i crated a base plate on which i can mount my motors on.
Its nothing complex just a plate with holes for motors. The robot would have 8 motors so i would have to design a motor deriver for it so i will start working on it in parallel 
![](https://fabricate.hackclub-assets.com/0ea9f273e61136c30afe4af3657d8d1b1f25330a7a1001c048f83b8f9af20cb2/image-png/image.png)

![](https://fabricate.hackclub-assets.com/8d31fdb2e87418225aa51386af8e6a585d82c52c4c358c2dab4ffafee3efa23d/image-png/Screenshot%202026-11-09%20152226.png)

**Total time spent: 1h**

# November 11, 2026: New 3d Design
<!-- fabricate:entry 2612 -->

So, I made some changes, i changed the mortar i was using . I initially i was planning on using mg996r  and now i am using mg90 because it is smaller and light , and because i changed my mortar i would also have to change my 3d design so i did just that 
![](https://fabricate.hackclub-assets.com/15b8bcdf70ecc324d3e696ef9228117afa817d2d9fa7b0d64684fe286cfab51c/image-png/Screenshot%202026-11-11%20133226.png)
and i design brackets and legs also 
![](https://fabricate.hackclub-assets.com/9e211cab94724799b32fba58ce9a3746cdd948c2ad045ab0e6bf73ea5964a3da/image-png/image.png)
![](https://fabricate.hackclub-assets.com/7aad51f7c1662fcb2305c5a78e42f89639391246ab1d4ac6eb3d12a5d32ca0ba/image-png/Screenshot%202026-11-11%20133640.png)
Now i wll start working on the pcb for the robot
![](https://fabricate.hackclub-assets.com/1ab4a3bb3f3119c20fee5d2ccf7ed6bd41894306ee86543caeb195158517fbcd/image-png/Screenshot%202026-11-11%20133234.png)
![](https://fabricate.hackclub-assets.com/6972e8e281ae375e3565bdd02f6ce56b4e0db0e115e199931b1e421f5c27daed/image-png/Screenshot%202026-11-11%20133242.png)

**Total time spent: 4h 12m**

# November 16, 2026: PCB Schematic
<!-- fabricate:entry 3198 -->

After finishing the 3D design i am now working on the PCB , I want it to have built power distribution so i don't have to use another servo driver and i would be using an stm32 s3 board for this project. I have just started work on it so not much is done yet.
![](https://fabricate.hackclub-assets.com/3726a864f3c7bff97d5570e669ecc78909a88b5566402ef6f24ce1d432e15bb5/image-png/Screenshot%202026-11-11%20162742.png)

**Total time spent: 30m**

# November 17, 2026: PCB Schematic
<!-- fabricate:entry 3297 -->

Did some more work on my PCB schematic. I wired all the servos to the stm 32 and in between i add a protection circuit. I learned about it when i was doing research for power delivery to the servo.
![](https://fabricate.hackclub-assets.com/b87313069dccff41fb24c47c0e31911ff64644a8811936b23a864379b56fb7d6/image-png/Screenshot%202026-11-17%20162811.png)
its basically 2 resistors in series with one of them being connected to ground, the first resistor is of 220Ω and the other one is 10KΩ.There is still a lot to do 
Progress till now ⇓
![](https://fabricate.hackclub-assets.com/682e7fd7e509a477c73328e80d3c263f605cc5f8a1245e2ccbd541fc805dbed6/image-png/Screenshot%202026-11-17%20162832.png)

**Total time spent: 48m**

# November 18, 2026: PCB Schematic
<!-- fabricate:entry 3399 -->

This time i worked on the power system a bit. Schematic is now starting to get complex to navigate ,atleast for me.I am using an INA219AXD chip to moniter battery levels
![](https://fabricate.hackclub-assets.com/3123938ec6a9d04419cf747cb5afb3ae36d4cefc2ef639256e853f84a219ec1a/image-png/Screenshot%202026-11-18%20174607.png)
and added a 2n7002 mosfet and that's it. I don't free time to finish it in one go so i have to do finish it in small chunks 
![](https://fabricate.hackclub-assets.com/fa33abad92ffa429ccc2b8074610bcdb29e1ed989872daf87a1ab86cd8186ddb/image-png/Screenshot%202026-11-18%20174621.png)

**Total time spent: 30m**

# November 23, 2026: PCB Redesign
<!-- fabricate:entry 3766 -->

while creating the schematic for the PCB i realised that ESP.32 s3 would be a bit overkill and many of the gpios were not being used and i am also constrained by space so decided to change it to esp.32 s2 mini which would be more appropriate for this project. And this i added some capacitor also as it would smooth out any voltage fluctuation .
![](https://fabricate.hackclub-assets.com/144340a423d18b2519c1dba9006626a2dceb9ddbb2f111c1fa0eed47a7a28154/image-png/image.png)

**Total time spent: 1h**

# November 24, 2026: PCB Schematic
<!-- fabricate:entry 3837 -->

Finally finished MY PCB schematic, It took forever 
![](https://fabricate.hackclub-assets.com/f47aeba2b7e5fbc9f7997dceb4ebb8dd4461aca7be4fb0c5555007bfeebe8198/image-png/image.png)
It looks very chaotic but not that complex. I just added option for battery and sensing battery voltage then some protection and power delivery. I might label the pcb later but for now i am done.

**Total time spent: 1h**

# November 24, 2026 (entry 2): PCB Routing
<!-- fabricate:entry 3876 -->

I placed all the components on PCB and i tried a few layout . This was the first time I designed a PCB this complex and i did take help from internet and AI
![](https://fabricate.hackclub-assets.com/95625295792b5a9c5dbe080d9c250681c803356600dc5aafa2e83555ad4469cb/image-png/Screenshot%202026-11-24%20174028.png)
It still took a while to finish. AT last i just added the 3d design and it was done. Now i just have to work on the firmware part
![](https://fabricate.hackclub-assets.com/f71f6de4658d3559eef9557659bed38c402f50297df712670dd5029d9c95cbf2/image-png/Screenshot%202026-11-24%20174154.png)
![](https://fabricate.hackclub-assets.com/47f79114601f59794639bc5314c9c604be3bb9da0410972d2e122208af3fc25b/image-png/Screenshot%202026-11-24%20174259.png)

**Total time spent: 4h**

# November 26, 2026: Firmware
<!-- fabricate:entry 3945 -->

The test firmware is complete I actually vibe coded this bcz i dont know how the robot would behave so i cant make software for it yet
![](https://fabricate.hackclub-assets.com/09c817e469662b2939b987ca68cab23774016bed014026f436cf653e370005b2/image-png/image.png) 
Then I compiled all the different manufacturing files and organised them in my repository and my project is be ready to ship

**Total time spent: 1h**

# November 27, 2026: Circuit Diagram
<!-- fabricate:entry 4002 -->

After working for so many hours on this project when i was about to ship and i was checking princes for different components i found that just the PCB costs more then 150 USD which is ludicrous and is not possible. S o i made a alternate circuit with Arduino Uno and servo driver. i wasted so many hours designing this PCB  so i am still including it in the repo but in V1 folder and  i am going to follow the Arduino Uno Circuit diagram. I also tweaked the firmware for Arduino Uno 
![](https://fabricate.hackclub-assets.com/1bf3efe21693a576b5c3009a4b8f5188d2f76fdc478489e97492584d7a005836/image-png/image.png)

**Total time spent: 1h**

# December 3, 2026: Some fixes
<!-- fabricate:entry 4519 -->

I had to mount my pcb on the pcb but the PCB was too big so i had to do the layout and routing again

![](https://fabricate.hackclub-assets.com/ee1ab09b400c53f6b1fdaa9d11eec128b64be92a0685c76d98414a439f1cdfb1/image-png/Screenshot%202026-12-03%20143500.png)

![](https://fabricate.hackclub-assets.com/6e671bf529fcf4be6a89280ec4ef40b2c5197f6a24b57b44ff1c3d22a9445e8c/image-png/Screenshot%202026-12-03%20143513.png)
This time the routing was way trickier bcz there was way less space. After that i replaced the old PCB with the new one and in the 3D design i added two mounting holes they are off centred i know but that was the best i could do bcz the PCB was already really cramped and i also made the bracket and legs a bit thicker and added fillet to all parts. The PCB is going to be mounted using a nut and bolt not a screw. 
![](https://fabricate.hackclub-assets.com/e3558b2f5f724017e337c7e377c55a28496dae98027679fb61be7abb408e63fe/image-png/Screenshot%202026-12-03%20150351.png)
![](https://fabricate.hackclub-assets.com/6e26e59842716dd2b2720c563651714098e19eb1a40b1beb0d1d8671f003e0b7/image-png/Screenshot%202026-12-03%20150354.png)

**Total time spent: 1h**

# December 3, 2026 (entry 2): Fixes
<!-- fabricate:entry 4557 -->

Added extra supports to the bracket, i tried adding fillets first but did not work so i first added extra support and smoothed out it using fillets.
![](https://fabricate.hackclub-assets.com/4113c6816643704ab39a0309829afdacd6b9326067f4cb245bf5d23216b070ef/image-png/Screenshot%202026-12-03%20194637.png)
and updated the cart also, if i used PCB then i would need 20USD  since i am using Arduino UNO i would only need servo driver

**Total time spent: 1h**

# December 15, 2026: Some changes
<!-- fabricate:entry 6403 -->

So , initially i was planning to use my custom pcb for this project but then i searched for the cost and found that its too expensive and if i use a PCB  my whole budget would go towards it so i decided to use a Arduino UNO and servo driver. My bad for not including the screenshots i think i  forgot. Total would be 8usd for driver and 12usd for the 3d print from print legion

![](https://fabricate.hackclub-assets.com/1df996a9e6c37011b9162fe595cabf56b23f9ff5bc78dbe1f3b210db414751b8/image-png/image.png)
![](https://fabricate.hackclub-assets.com/1c3d66e192b4f8e756e7d82dd4a90e4b7fa17a00c067286bc8fa156d33dc0bc5/image-png/Screenshot%202026-11-27%20094205.png)

**Total time spent: 6m**

# December 21, 2026: BOM fixes
<!-- fabricate:entry 7283 -->

I updated the BOM and only considered the cost of item i need to purchase and need a grant for and i added a ownership column in it, Total of the items i need now is around 28usd

![](https://fabricate.hackclub-assets.com/0393b928410c4c8e4e9a5a9908527ce7976b3de15b6e8b66e5a2309ad6d6a9e4/image-png/image.png)

**Total time spent: 6m**
