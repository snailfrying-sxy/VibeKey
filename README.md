# VibeKey C5

An **ESP32-C5 desktop control panel** for working with AI coding agents. The R1 carrier brings together six dedicated buttons, three push encoders, an SPI display, a status LED and two PDM microphone inputs. It is designed to work with a computer-side terminal bridge such as [vibetty](https://github.com/second-state/vibetty).

[中文](README.zh-CN.md) · [KiCad project](hardware/r1/VibeKey_C5_R1.kicad_pro) · [R1 review guide](docs/r1-review.md) · [Fabrication review files](fabrication/r1/)

![KiCad rendering of the VibeKey C5 R1 component side, with six buttons, three encoder locations and peripheral connectors](docs/images/r1-top.webp)

## What R1 does

| Area | R1 design |
| --- | --- |
| Controls | Six B3F-1000 buttons and three EC11E15204A3 push encoders. The PCA9535CPW reads the nine switches, while the encoder A/B signals go directly to the MCU. |
| Display and feedback | An 8-pin SPI display header with PWM backlight control, plus a WS2812B status LED driven through an AHCT level shifter. |
| Audio input | Two PDM microphone module headers. Clock and data are shared. Opposite channel-select levels distinguish left and right. |
| Carrier | Bottom-mounted ESP32-C5-DevKitC-1 v1.2, an 88 × 117 mm two-layer PCB, four 3.2 mm unplated mounting holes, and a copper keepout at the antenna. |

The hardware provides inputs and outputs for functions such as accept, reject, retry, navigation and voice capture. The published software is a MicroPython bring-up script for inputs and RGB. End-to-end terminal control depends on compatible firmware and a host bridge.

## What you can review

- Editable KiCad 10 schematic and PCB, with project-local symbols and footprints. [Hardware directory](hardware/r1/)
- Schematic PDF, 1:1 assembly views, BOM, SMT placement CSV, and a Gerber/drill archive for prototype review. [Fabrication files](fabrication/r1/)
- Checks to run before ordering, powering, or attaching modules, with the R1 connector pinout and the optional interrupt jumper. [R1 review guide](docs/r1-review.md)

**Validation status.** KiCad 10.0.6 reported zero ERC and DRC violations, zero unconnected items, and zero schematic-to-PCB parity issues under the R1 project rules. The Gerber ZIP contents and checksums were verified. Mechanical fit, assembled-board electrical behavior, wireless performance and dual-microphone capture still need bench validation.

## Origin and attribution

R1 was developed from the VibeKey C5 electrical reference. It has a distinct carrier-board layout, module headers and through-hole controls. This repository documents the R1 implementation. Standard footprint files bundled for portability retain their KiCad library terms. The upstream terminal bridge and any separately obtained firmware have their own terms. [Attribution and scope](docs/attribution.md)

Start with the [R1 review guide](docs/r1-review.md). It links the source, manufacturing review files and tests that can be repeated from the checkout.
