# JARV-E

JARV-E is a proposed desktop AI companion for people who learn, teach and build. It is inspired by Tony Stark’s J.A.R.V.I.S. and designed to give spoken guidance and show diagrams while someone works on a hands-on task.

![JARV-E concept with a projector in the base, fixed arm and nodding face](jarve-concept.png)

*Concept render. The FreeCAD files show the current mechanical design.*

During a practical task, checking instructions can mean setting down a tool or looking away from the work. JARV-E is designed to bring a document camera, a projected visual and a visible assistant status display together at the desk. We want to test whether this makes guidance easier to follow than using a laptop alone.

## Prototype and demo

The laptop is planned to run the local AI, camera text recognition and speech software. The ESP32 is planned to control the OLED face, nodding servo and work light. A wall-powered projector sits inside the base. The printed arm stays fixed, and the OLED and camera housing pivots at its tip.

The planned integrated demo uses a printed LED circuit instruction. JARV-E would read the page, explain a step aloud and project a prepared circuit diagram. The first voice test is a separate laptop-only milestone scheduled for December 4, 2026.

| Area | Status |
| --- | --- |
| Proposal and prototype scope | Documented |
| FreeCAD base, arm and head | Preliminary models available |
| Budget | RM840 estimate, including RM140 for shipping and contingency |
| JARV-E voice test | Scheduled. Recording and results pending |
| Integrated hardware and software demo | Planned |

## Project files

- [Problem statement](problem-statement.md) and [case for the physical design](physical-design-proposal.md)
- [Build and demo plan](project-plan.md)
- [Draft bill of materials](draft-bom.md)
- FreeCAD models for the [base](jarve-base-latest.FCStd), [lid and arm](jarve-lid-arm-latest.FCStd) and [head](jarve-head-latest.FCStd)
- [Voice test instructions and results](voice-test.md)

The CAD models share a common assembly coordinate system. Check actual component dimensions, cooling, fasteners and printer bed clearance before printing. The base footprint is 220 × 220 mm. The user supplies the laptop, printer and Bluetooth speaker.
