# JARV-E project plan

## Project overview

JARV-E is a desktop robotic AI companion for people who learn, teach and build. Inspired by Tony Stark’s J.A.R.V.I.S., it is designed to answer questions aloud, scan printed material and project helpful diagrams into the workspace.

The prototype combines a laptop running a local AI model with an ESP32-controlled OLED face and nodding head. The wall-powered projector sits inside the base. A fixed curved arm supports the face and enclosed camera.

## Planned demonstration

A user shows JARV-E a printed instruction for a simple LED circuit and asks, “Can you explain this?” JARV-E captures the page, extracts its text, explains the instruction aloud and projects a prepared circuit diagram. Its face shows that it is listening and thinking, then nods as it responds.

Test whether the camera can read a clear printed page, whether the response relates to the instruction, and whether the projected visual is useful. Ask a few users for feedback and compare the experience with using the laptop alone.

## Build plan

1. **Funding package:** Finalize the pitch, design, timeline and BOM.
2. **Laptop assistant:** Test the local model, microphone, speaker and voice service.
3. **Vision and projection:** Read printed text with the camera and display a prepared diagram.
4. **Robot face:** Connect the ESP32, OLED and nodding servo.
5. **Physical build:** Model, print and assemble the base, arm and component mounts.
6. **Integration and testing:** Connect the systems, test the demo and fix issues.

The physical design needs actual component measurements before final print files can be called ready. If integration takes longer than expected, demonstrate the systems separately: document reading and projection on the laptop, plus the animated face and nodding head.

## Software plan

- **Laptop:** Capture audio and camera images, extract printed text, send relevant text to the local AI, produce spoken responses and display prepared visuals.
- **ESP32:** Receive commands from the laptop and control OLED expressions and the head servo.
- **Connection:** Initially, a USB cable between laptop and ESP32.

Camera-reading software and the voice service still need to be selected and tested. A cloud voice API requires internet; the local AI model itself can run on the laptop. Never publish API keys in the repository.

## Prototype status

- The concept render and preliminary FreeCAD models are included. Hardware fit, cooling and printability require verification.
- The [laptop voice test](voice-test.md) is scheduled for December 4, 2026. The integrated demo remains planned.
- Supplier quotes and lead times remain to be confirmed before purchasing.

Printer bed dimensions and measurements of the chosen components are needed before producing final component-specific mounts.
