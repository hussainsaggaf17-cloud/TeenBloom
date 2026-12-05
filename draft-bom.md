# JARV-E draft bill of materials

Status: planning draft, not a confirmed shopping list. Budget target: RM1,000. The laptop is assumed to be supplied by the user and is not included in the purchase total.

| Item | Quantity | Estimated allowance (RM) | Notes |
| --- | ---: | ---: | --- |
| HY300 Pro projector | 1 | 250 | Price supplied by the user; confirm exact listing and included power adapter. |
| ESP32 basic IoT kit | 1 set | 51.90 | GI Electronic kit includes ESP32, USB cable, 128x64 OLED, breadboard, buttons, jumper wires, resistors and small LEDs. https://www.gie.com.my/shop.php?action=wireless/wifi/iot_esp32_basic |
| Small servo and mounting hardware | 1 set | 20 | Nods the face; check load and compatibility. |
| Servo power supply and electrical components | 1 set | 40 | Confirm voltage and current after choosing the servo. |
| USB webcam | 1 | 60 | Document capture; price unconfirmed. |
| Microphone | 1 | 35 | Connect to laptop. |
| Bluetooth speaker | 1 | 0 | User-owned; test laptop pairing and voice delay. |
| LED work light and switching components | 1 set | 20 | Estimate; confirm module, power supply and ESP32 switching requirements. |
| HDMI adapter | 1 | 25 | Draft allowance; confirm laptop ports and exact adapter. No HDMI cable included in this allowance. |
| 3D printing material, base, mounts, rubber feet and fasteners | 1 set | 120 | User owns a 3D printer; projector enclosed in ventilated base, fixed arm and nodding head. |
| Voice service, one month | 1 | 40 | Planning allowance for one provider; confirm plan, exchange rate, taxes and actual usage. May be recurring. |
| **Estimated total** | | **661.90** | Excludes delivery and contingency; estimates require sourcing. |

## Items to confirm

- Exact projector dimensions, weight, mounting method, power requirements and delivery.
- The kit does not list a servo or work-light LED: these remain separate. Confirm servo load, mounting, power supply, exact adapter, all supplier prices and availability.
- Cost of printing material, plus a stable base, fixed arm and projector ventilation.
- Test the user-owned Bluetooth speaker with the laptop; confirm whether suitable cables are already owned. A microphone needs to be purchased.
- Voice provider, subscription or usage costs, and competition rules for funded recurring fees. Cloud voice needs internet; the local AI model can still run on the laptop.
- LED work-light module and compatible switching and power components.
- Actual API keys must not be saved in a public repository.

The motorized elbow, gripper and wheeled following base are not part of the main prototype BOM. A suitable local model, document text recognition and speech software still need to be selected and tested.


## Shopee source candidates (5 December 2026)

These are candidates, not confirmed selections or prices. BOM allowances above remain unchanged. Verify exact variants, seller and checkout prices.

- Projector: https://shopee.com.my/HY300-PRO-Smart-Mini-Cinema-Projector-%E6%8A%95%E5%BD%B1%E4%BB%AA-Android13-Wifi-6-LCD-Bluetooth5.2-Support-4K-Full-HD-2-16G-i.495878299.40802039189 — HY300 Pro, listed RM218.88; Magcubic branding not confirmed.
- ESP32 kit: https://shopee.com.my/ESP32-Super-Learning-Kit-94PCS-Including-OLED-Code-Tutorial-Breadboard-LED-Diodes-ESP32-Development-Board-i.1929432663.45767844961 — listing showed RM49.80 after voucher; confirm kit contents and non-voucher price. Budget still uses the RM51.90 GI Electronic kit above.
- Servo: https://shopee.com.my/Servo-Motor-%28-SG90-%29-180%C2%B0C-%28-511003074-%29-i.277381089.8585831400 — RM10; verify torque and mounting.
- Webcam/microphone: https://shopee.com.my/1080P-USB-Webcam-with-Microphone-for-PC-Laptop-Supports-Online-Classes-Kamera-Web-USB-1080P-dengan-Mikrofon-untuk-PC-Laptop-Menyokong-Kelas-Dalam-Talian-i.188678203.47153237994 — RM29.41 after voucher; built-in mic and document focus need testing. Separate microphone allowance remains.
- 5V adapter candidate: https://shopee.com.my/5V-2A-UK-3-Pin-USB-Power-Adapter-Micro-USB-Cable-Type-C-Adapter-i.43100932.28478065505 — price unverified; servo voltage/current and wiring need confirmation.
- HDMI adapter candidate: https://shopee.com.my/USB-Type-C-to-HDMI-Adapter-4K-USB-3.1-Plug-Play-for-Laptop-MacBook-Samsung-Monitor-TV-Penyesuai-USB-C-ke-HDMI-4K-USB-3.1-Palam-dan-Main-untuk-Laptop-MacBook-Samsung-Monitor-TV-i.188678203.54522304978 — RM13.47 observed; requires compatible USB-C video output and appropriate HDMI connection.
- Filament candidate: https://shopee.com.my/FULLJOY-PLA-Filament-3D-printing-material-1KG-1.75mm-i.1571653196.44114136977 — RM42.90–45.90; check printer compatibility and actual spool count. Heat exposure near projector requires testing and suitable material.
- Fasteners: https://shopee.com.my/M3-Screws-Bolts-Nuts-And-Washers-Assortment-Kit-Metric-Phillips-Pan-Head-For-3D-Printer-And-DIY-Projects-240Pcs-i.188678203.25870932185 — RM14.07 after voucher; verify required sizes.
- Work light, switching components, rubber feet and sources for owned laptop, speaker and 3D printer: not yet sourced.
- Voice subscription is a service, not a Shopee item; identify provider and permitted funding before final BOM.
