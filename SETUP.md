# TeenBloom hardware and software

Open index.html for the touch interface. For the hardware button, run the bridge on the Jetson desktop as described below.

## Wiring

```mermaid
flowchart LR
  D2["Uno D2 · internal pull-up"] --- SW["Normally open push button"] --- GND["Uno GND"]
  UNO["Arduino Uno"] <-->|USB data and power| J["Jetson Orin Nano"]
  CAM["USB camera"] -->|USB| J
  J -->|Display connection| SCREEN["Portable display"]
  PSU["Jetson power adapter"] --> J
```

The button closes D2 to ground when pressed. On a four-legged switch use terminals that have continuity only while pressed.

## Button setup

1. Open firmware/TeenBloomButton/TeenBloomButton.ino in Arduino IDE. Select Arduino Uno and its port, then upload. Close Serial Monitor.
2. On the Jetson install the serial dependency with `sudo apt install python3-serial`. Connect the Uno using a USB data cable. Find the device with `ls /dev/ttyACM* /dev/ttyUSB*`.
3. In this folder run `python3 button_bridge.py /dev/ttyACM0`, substituting the actual port. The first press opens the local browser page. Later presses send events to the open page. Leave the bridge running.
4. For JARVIS integration the Uno emits PTT_DOWN and PTT_UP at 115200 baud. The bridge owns the serial port and exposes press count and held state at http://127.0.0.1:8765/button. Audio capture and JARVIS integration are separate from this button bridge.
