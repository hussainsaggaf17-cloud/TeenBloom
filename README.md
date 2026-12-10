# TeenBloom

TeenBloom is a desk device for teenagers that brings a mood check-in, prayer and good deeds, study goals, and exercise logs into one routine. An Arduino Uno reads a physical push button and a Jetson Orin Nano runs the app. Entries stay in the browser on the device.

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
