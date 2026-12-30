# Quadruped V1 bill of materials

[Download the parts list as CSV](V1/Electronics/BOM.csv) · [Leg fit checks](V1/Assembly/FIRST-LEG.md) · [Assembly guide](V1/Assembly/)

Quantities cover one four-legged prototype. Use the common parts and **one** battery configuration. The original STEP and body plates use tray 11. The [current AA plates](V1/Printing/AA-full/) use parts 15 and 16.

| Configuration | Printed parts | PT M2 × 8 screws |
|---|---:|---:|
| Slide-out AA cartridge | 16 | 16 |
| Original lithium tray | 15 | 16 |
| Earlier screw-on AA case | 16 | 20 |

## Common printed parts

| Part | Qty | Placement |
|---|---:|---|
| [01 hip fork](V1/STL/01-fork.stl) | 2 | Front right and rear left |
| [01 mirrored hip fork](V1/STL/01-fork-mirror.stl) | 2 | Front left and rear right |
| [02 thigh](V1/STL/02-thigh.stl) | 2 | Front right and rear left |
| [02 mirrored thigh](V1/STL/02-thigh-mirror.stl) | 2 | Front left and rear right |
| [03 shin](V1/STL/03-shin.stl) | 4 | One per leg |
| [10 deck](V1/STL/10-deck.stl) | 1 | Chassis |
| [12 guard](V1/STL/12-guard.stl) | 1 | Electronics cover |

## Actuators and fasteners

| Part | Qty | Use |
|---|---:|---|
| [SG90 positional servo, 180°](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114) | 8 | One hip and one knee per leg. Check the kit for horns and screws. |
| Double-arm servo horn | 8 | Match the shaft spline and nominal 32 mm length. |
| Servo shaft screw | 8 | One per horn. |
| Servo ear screw | 16 | Two per servo. Check the thread and length on the fit gauge. |
| Nylon cable tie | 16 | Two per horn. Target a 2.5 × 0.9 mm strap with a small head. |
| PT M2 × 8 pan-head screw for plastic | 16 | Eight for the forks, four for the battery mount and four for the guard. |

## Control and wiring

| Part | Qty | Use |
|---|---:|---|
| ESP32 DevKitC | 1 | The CAD assumes a 56 × 29 mm board. Check USB access, header height and antenna clearance. |
| [PCA9685 servo driver, VLT-MD032](https://www.devicemart.co.kr/goods/view?no=15961031) | 1 | Use eight of the 16 channels. Plan a mount for this board. The CAD shows a 32 × 11 mm distribution board placeholder. |
| I²C jumper leads | 4 | SDA, SCL, logic supply and common ground. |
| Servo power harness, connectors, insulation and mounting pads | 1 set | Use a separate servo supply. Size the wiring and distribution path for measured current. |

## Slide-out AA cartridge

| Part | Qty | Use |
|---|---:|---|
| [15 fixed rail with integrated latch](V1/STL/15-AA-rail.stl) | 1 | Attach to the existing deck with the four battery mount screws. |
| [16 sliding drawer](V1/STL/16-AA-drawer.stl) | 1 | Holds the removable AA holder. |
| [Flat four-AA series holder, 12784583](https://www.devicemart.co.kr/goods/view?no=12784583) | 1 | Nominal 64 × 58 × 16 mm with a 5.5 × 2.1 mm barrel plug. Check the loaded holder against the 65.6 × 59.4 × 17.8 mm pocket. |
| Matched AA cells | 4 | Verify pack voltage and current under load before connecting electronics. |
| [Female DC jack, SZH-LC002](https://www.devicemart.co.kr/goods/view?no=1321144) | 1 | Candidate mating connector. Verify polarity, current rating and cable clearance. |

The AA cartridge defines the mechanical fit. Controller regulation, servo supply, fuse, disconnect and load testing remain open. For the earlier screw-on AA case, substitute one bridge (13) and one tray (14) for parts 15 and 16 and add four PT screws. A replacement fork counts toward the two standard forks above.

## Original lithium tray

| Part | Qty | Use |
|---|---:|---|
| [11 battery tray](V1/STL/11-battery-tray.stl) | 1 | Mount beneath the deck. |
| [BETAFPV LAVA 2S 450 mAh XT30 LiHV](https://www.falconshop.co.kr/shop/goods/goods_view.php?category=019003&goodsno=100089513) | 1 | Sizing candidate, 63 × 16 × 14 mm. Requires a compatible LiHV charger. |
| Servo regulator | 1 | The [UB5V-5A](https://www.falconshop.co.kr/shop/goods/goods_view.php?goodsno=100004015) defines the 43 × 21 × 10 mm envelope. Verify a suitable output voltage and load rating before use. |

## Bench testing and optional prototyping

| Part | Qty | Use |
|---|---:|---|
| Current-limited regulated servo supply | 1 | Test one unloaded servo first. Check voltage against the servo rating. |
| USB data cable | 1 | Power and program the ESP32 during bench tests. |
| [SZH-EK366 step-down converter](https://www.devicemart.co.kr/goods/view?no=1386375) | 1 | Optional 12 V bench setup only. The [specification](https://www.devicemart.co.kr/goods/view_contents?no=1386375&setMode=pc&zoom=1) lists a 9 V minimum input and 5.2 V output. Verify compatibility before use. Four AAs cannot drive this converter. |
| [VLT-PCB005 double-sided perfboard](https://www.devicemart.co.kr/goods/view?no=15959405) | 1 | Optional 20 × 80 mm board for a soldered breakout. |
| [Straight male headers, 1 × 40, 2.54 mm](https://www.devicemart.co.kr/goods/view?no=1077100) | 1 strip | Optional. Cut three eight-pin rows for a DIY breakout. Skip if using populated servo headers. |

## Physical checks before duplicating parts

- **Servo** — [Vendor reference](https://torqpro.com/product/sg90-analog/) lists 9 g and 1.8 kgf·cm stall at 4.8 V. [Seller-linked drawing](https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf) shows smaller case dimensions than the manufacturer's general specification. The model assumes 22.7 × 12.2 mm, tab span 32.2, tab pitch 27.6, shaft offset 5.5 from case centre and horn front 15 above the tab seat. Confirm actual hole positions, output axis and height, wire exit and hub diameter. The 32 mm double horn sits in a 1.65 mm deep pocket. See the [leg fit checks](V1/Assembly/FIRST-LEG.md).
- **Structure** — Each removable fork has two vertical pilot holes spaced 29.8 mm. The deck clearance is Ø2.44 and the PT pilot is Ø1.50. Engagement is 5.0 mm in the forks and 5.4–5.6 in tray or guard bosses. Shanks follow the pilot diameter in CAD. Actual thread formation, driver clearance with wires and repeated removal require testing.
- **Original lithium tray** — Use a dummy first. The tray has 64.4 mm between end lips and 17.8 mm between side lips. The 16 mm vertical space includes two nominal 1 mm pads. Adjust soft padding for the actual pack without compression. Verify wire, balance lead and connector routing, provide strain relief, and secure the connector away from moving parts. XT30 shown as an envelope. The CAD does not establish a complete electrical installation.
- **Power** — Remain on a current-limited bench supply until regulation, transient draw of eight actuators, controller resets, battery protection, isolation and disconnect have been addressed. Do not apply raw 2S voltage to SG90s or route servo power through the ESP32. Use the [servo supplier's separate-power guidance](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114). The wiring overlay is schematic. Battery protection, fuse, charger, suitable current paths and actual harness termination still need electrical design.
- **Load** — Neutral standing knee moment from a 150 g static toe load is about 0.26 kgf·cm. The corresponding maximum in the sampled range is about 0.48 kgf·cm. Neither is a continuous rating. Inspect for heat, tooth play, loose ties, bending and sideways load. The two parallel axes enable fore–aft and vertical foot motion only. The rounded PLA tips may slip, and the walker still needs gait and stability tests.
