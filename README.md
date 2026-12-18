# MacroPad V2

This is an improved version of a <a href='https://github.com/theNeonTerminal/Macro-Pad'>Macro Pad</a> I made just some time ago


![Platform](https://img.shields.io/badge/Platform-ESP32S3-087F8C?style=flat-square) ![Connectivity](https://img.shields.io/badge/Connectivity-Wired_and_Wrieless-4967C6?style=flat-square) ![Firmware](https://img.shields.io/badge/Firmware-Arduino_C%2B%2B_and_Python-00979D?style=flat-square)

--- 

## About

This is a project I made to mess around more with `python`, `arduino-cli`, and ESP32 S3 USB HID and wireless capabilites

Each button has its own function that can be changed via software I made specifically for this

> [!IMPORTANT]
> **Arduino IDE ESP32 board package: version `2.0.17`.** Use **ESP32 by Espressif Systems v2.0.17** for this project. The current firmware does **not compile with newer core versions** due to changes made to the Bluetooth API by Espressif.

---

## Hardware Design

<div align="center">

### PCB 3D View

![3D PCB view](./View/3d1.png)
![3D PCB view](./View/3d2.png)

>[!NOTE]
> Schematic and Footprint PDFs available in `./View/`

</div>

---

## Features

- Customize key functions via software (no coding need!)
- 10 Individual buttons and a static RGB LED strip and backlight
- BLE and Wired Modes Avalable
- Works on all 3 OSes (Linux is still in development)
- Modular Code Structure across python and C++
- Rotary Encoder for extra functions

## Current Limitations

- Linux is still in development and might cause some issues (open menu keybind is not customizable and is set to only Super + Space)
- Recording Custom macros is still in development
- Code might a little messy with little to no comments at all
- Git commit history very messy

---

## Bill of Materials(BoM)

(Also available in `./BoM.csv`)

(3D Model also available in `./MacroPad-V2.step`)

| Reference | Qty | Value | Footprint |
|---|---:|---|---|
| C1,C2 | 2 | 10uf | `Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` |
| C3,C9 | 2 | 1uf | `Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` |
| C4 | 1 | 0.1uf | `Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` |
| C5,C6,C7,C8 | 4 | 104uf | `Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` |
| D1,D2,D3 | 3 | LED | `LED_SMD:LED_0603_1608Metric_Pad1.05x0.95mm_HandSolder` |
| D4–D19 | 16 | WS2812B | `LED_SMD:LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm` |
| J1,J2 | 2 | USB_C_Receptacle_USB2.0_16P | `Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal` |
| J3 | 1 | Conn_01x02_Pin | `Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical` |
| Q1,Q2 | 2 | SS8050 | `Package_TO_SOT_SMD:SOT-23` |
| R1,R2,R3,R4 | 4 | 5.1k | `Resistor_SMD:R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` |
| R5,R6,R7 | 3 | 1k | `Resistor_SMD:R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` |
| R8–R23 | 16 | 10k | `Resistor_SMD:R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` |
| SW1–SW10 | 10 | SW_Push | `PCM_Switch_Keyboard_Cherry_MX:SW_Cherry_MX_PCB_1.00u` |
| SW11 | 1 | RotaryEncoder_Switch | `Rotary_Encoder:RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm` |
| SW12 | 1 | SW_SPDT | `spdt:SW_ATE1D-2M3-10-Z` |
| SW_11,SW_12 | 2 | SW_Push | `Button_Switch_SMD:SW_SPST_CK_RS282G05A3` |
| U1 | 1 | CH343P | `Package_DFN_QFN:WCH_QFN-16-1EP_3x3mm_P0.5mm_EP1.8x1.8mm` |
| U2 | 1 | AMS1117-3.3 | `Package_TO_SOT_SMD:SOT-223-3_TabPin2` |
| X1 | 1 | ESP32-S3-WROOM-1-N16R8 | `ESP32-N16R8:ESP32S3WROOM1N8R2` |

---

## NOTE FOR Hyprland Users:

`pynput` normally dosent work in hyprland for some reason, a fix I found involves installing

`sudo pacman -S xorg-xwayland`

and running the program with `QT_QPA_PLATFORM=xcb python main.py`

Its just installing xwayland and running with xwayland instead of hyprland like `python main.py` would normally do
