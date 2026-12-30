# Quadruped V1

A 3D-printed ESP32 walker with two SG90 servos per leg. The current prototype uses a rear-loading AA drawer with a printed release tab. The robot measures about **152 × 146 × 125 mm** in its neutral stance.

[Full AA model](V1/CAD/STEP/Quadruped-V1-AA-slide.step) · [STL files](V1/STL/) · [P2S print plates](V1/Printing/) · [Assembly](V1/Assembly/) · [Electronics](V1/Electronics/)

![V1 chassis and four legs shown with the original battery tray](V1/Assembly/review/overview.png)

## Bill of materials

Quantities for one **sliding AA build**. [Full BOM and alternatives](BOM.md) · [Parts list (CSV)](V1/Electronics/BOM.csv)

| Part | Qty | Where it goes |
|---|---:|---|
| [01 fork](V1/STL/01-fork.stl) + [02 thigh](V1/STL/02-thigh.stl) | 2 each | Front right and rear left |
| [01 mirrored fork](V1/STL/01-fork-mirror.stl) + [02 mirrored thigh](V1/STL/02-thigh-mirror.stl) | 2 each | Front left and rear right |
| [03 shin](V1/STL/03-shin.stl) | 4 | All four legs |
| [10 deck](V1/STL/10-deck.stl) + [12 guard](V1/STL/12-guard.stl) | 1 each | Chassis and cover |
| [15 rail with latch](V1/STL/15-AA-rail.stl) + [16 drawer](V1/STL/16-AA-drawer.stl) | 1 each | Rear-loading battery cartridge |
| SG90 positional servo, 180° | 8 | One hip and one knee per leg |
| Double-arm horn + shaft screw | 8 each | Check the servo kits first |
| Servo mounting screws | 16 | Two per servo |
| Small nylon cable ties | 16 | Two per horn |
| PT M2 × 8 mm screws for plastic | 16 | Eight for the forks, four for the guard, four for the rail |
| ESP32 DevKitC + USB data cable | 1 each | Controller and bench power for the ESP32 |
| PCA9685 driver (VLT-MD032) + I²C leads | 1 board, 4 leads | Eight servo signals. Board mount still needs fitting |
| Servo power harness, connectors and mounting pads | 1 set | Size for measured load |
| Flat four-AA holder + mating 5.5 × 2.1 mm jack | 1 each | Holder envelope 64 × 58 × 16 mm |
| Matched AA cells | 4 | Check voltage and current before powered use |
| Current-limited servo supply | 1 | Bench testing |

**16 printed parts** in total. The [AA cartridge](V1/Assembly/AA-slide/) replaces the original tray. The power system still needs load, regulation and protection tests. Keep the battery disconnected for mechanical checks.

## First build

1. Check one servo and horn against the [fit gauge](V1/STL/00-gauge.stl). The [bench prototype](Prototypes/leg-A/) uses a different hip mount.
2. [Print the two AA plates](V1/Printing/) once each. Assemble one [front leg](V1/Assembly/FIRST-LEG.md) before fitting the remaining servos.
3. Check the [drawer latch](V1/Assembly/AA-slide/Assembly.html) and [test the leg under support](V1/Assembly/GAIT.md). Download HTML viewers to run them offline.

## Design references

- [MiniKame](https://github.com/JavierIH/miniKame) — compact chassis
- [8DOF Quadrabot](https://github.com/gbrickell/8DOF_quadrabot) — eight-servo walking sequence
- [SpotMicroESP32](https://github.com/michaelkubina/SpotMicroESP32) — mechanical assembly and servo calibration
- [Leika](https://github.com/runeharlyk/SpotMicroESP32-Leika) — crawl gait and web controls
