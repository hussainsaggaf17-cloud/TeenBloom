# TeenBloom

<!-- Writing guide: replace each bracketed prompt with your own words, then delete this comment. -->

[Introduce TeenBloom in your own words. Who did you build it for, and what can they do when they press the button? The paragraph below is a technical reference you can edit.]

TeenBloom is a desk device for teenagers that brings a mood check-in, prayer and good deeds, study goals, and exercise logs into one routine. An Arduino Uno reads a physical push button and a Jetson Orin Nano runs the app. Entries stay in the browser on the device.

## See the finished build

[Upload your final photo here. Add a caption pointing out the button, Jetson, and display.]

[Download the final TeenBloom demo (MP4, 239 MB)](https://github.com/hussainsaggaf17-cloud/TeenBloom/releases/download/build-demo/TeenBloom-demo.mp4)

## Why I made TeenBloom

[Describe one moment from your own routine that gave you the idea. Why did you want these activities together? Why put a physical button on your desk?]

![Illustrated TeenBloom project poster](TeenBloom-poster.png)

## Try a check-in

Press the button to open TeenBloom. Answer the mood question, record a prayer and a good deed, then choose **Study mode** to set a learning goal or **Sport mode** to enter reps or kilometres. Recent entries appear after saving. To try the interface on another computer, open `index.html` in a browser.

## Build and run

See [the wiring diagram and setup instructions](SETUP.md) for the Arduino sketch, USB connection and Jetson launcher. The [bill of materials](BOM.csv) links the kits and printing material.

![FreeCAD assembly preview](hardware/assembly.png)

The [hardware folder](hardware/) contains the editable FreeCAD assembly, STEP export and printable 3MF. The [firmware](firmware/TeenBloomButton/TeenBloomButton.ino) reports button presses and releases to the [local bridge](button_bridge.py).

## Wiring diagram

```mermaid
flowchart LR
  D2["Uno D2 · internal pull-up"] --- SW["Normally open push button"] --- GND["Uno GND"]
  UNO["Arduino Uno"] <-->|USB data and power| J["Jetson Orin Nano"]
  CAM["USB camera"] -->|USB| J
  J -->|Display connection| SCREEN["Portable display"]
  PSU["Jetson power adapter"] --> J
```

## What I changed and learned

[Pick one real design decision, such as the position of the camera or the width of the printed rim. What did you notice, what did you change, and what happened when you tried it?]

## Why I want to go to Maker Faire Shenzhen

[Write one short paragraph in your own words. What would you show visitors? What would you like to learn from another maker? If you have checked that your passport is valid, you can mention that briefly. Finish with one idea you would bring home. Keep travel document numbers and photos private.]