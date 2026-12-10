# TeenBloom

TeenBloom is a desk device for teenagers that ensure teenagers are in a good mood and complete their routine like  prayer and good deeds, study goals, and exercise logs into one routine. An Arduino Uno reads a physical push button and a Jetson Orin Nano runs the app and the jarvis on a local AI which is Gemma 2b. Entries stay in the browser on the device.

## See the finished build

<img width="1448" height="1086" alt="image" src="https://github.com/user-attachments/assets/787aa284-481e-4b4e-ab12-0114fa1b3c53" />

[Download the final TeenBloom demo (MP4, 239 MB)](https://github.com/hussainsaggaf17-cloud/TeenBloom/releases/download/build-demo/TeenBloom-demo.mp4)

## Why I made TeenBloom

Have you ever wondered how many teenagers face stress everyday, well it is 60-70% due to school work and other activities , and that is why i created teenbloom which help the teenagers stay on track to their routine to ensure their lives are not stressful like last minute exam studies
![Illustrated TeenBloom project poster](TeenBloom-poster.png)

## Try a check-in

Press the button to open TeenBloom. Answer the mood question, record a prayer and a good deed, then choose you can choose a learning goal for the day to set a learning goal or the sport mode with the Yolov9 to enter reps or kilometres. Recent entries appear after saving. To try the interface on another computer, open `index.html` in a browser.

## Build and run

See [the wiring diagram and setup instructions](SETUP.md) for the Arduino sketch, USB connection and Jetson launcher. The [bill of materials](BOM.csv) links the kits and printing material.

![FreeCAD assembly preview](hardware/assembly.png)

The [hardware folder](hardware/) contains the editable FreeCAD assembly, STEP export and printable 3MF. The [firmware](firmware/TeenBloomButton/TeenBloomButton.ino) reports button presses and releases to the [local bridge](button_bridge.py).

## Wiring diagram

![Arduino Uno and breadboard push-button reference](hardware/button-wiring-reference.png)

Reference illustration. For the TeenBloom firmware, connect the button between D2 and GND using the internal pull-up.

## What I changed and learned

At first i made jarve but i realized that the project didn't really solve a problem in the real world , and i really wanted to create something that solves problems in the real world .

## Why I want to go to Maker Faire Shenzhen

I really haave immensen excitement to go to shenzhen , China because i want to buy the tech parts like Gpu since they are cheaper there to build my own local workstation to continue my passion in engineering . Please if you have extra seats for china , i would love to go .I also would want to share malaysia culture like my project and share it with the world . I have the money to buy the ticket last minute and i have an Active and valid passport. THANK FALLEN . SYED AMERHUSSAIN , MALAYSIA.
