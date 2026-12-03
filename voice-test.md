# JARV-E voice test

**Scheduled for December 4, 2026.** The first test checks whether JARV-E's voice is clear through the Bluetooth speaker and whether the output starts promptly. Record the speech engine and voice used.

1. Pair the speaker with the Windows laptop and select it as the audio output.
2. Use the chosen text-to-speech provider or run the built-in Windows speech baseline below. Compare the same lines if testing more than one voice.
3. Run the sample three times. Record how clearly you can hear the instructions, any delay or dropouts, and whether the voice suits JARV-E.
4. Add the results below and link a short recording if available.

Run the Windows baseline from the repository root. It uses the laptop's installed speech voice.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\voice-test.ps1
```

This script tests text-to-speech playback. The microphone, local AI response and ESP32 reactions are planned for later integration.

If the Windows speech engine cannot load a voice, paste these same lines into the chosen voice provider and play the result through the speaker:

> JARV-E online. Ready to help. Place the resistor on the breadboard. Then connect the long leg of the L E D to the resistor. Say next when you are ready to continue.

## Results

| Check | Result |
| --- | --- |
| Date, speech engine and voice | Pending |
| Bluetooth playback and intelligibility | Pending |
| Approximate delay or dropouts | Pending |
| Preferred voice and reason | Pending |
| Recording | Pending |
