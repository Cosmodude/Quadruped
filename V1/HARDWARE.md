# Quadruped V1 bill of materials

Quantities cover one four-legged land walker. The optional fit gauge and the earlier bench fixture are excluded. Check the actual hardware against the CAD before printing all four legs.

## Printed parts · 15 total

| Part | Quantity | Placement |
|---|---:|---|
| 01 fork | 2 | Front right and rear left |
| 01 mirrored fork | 2 | Front left and rear right |
| 02 thigh | 2 | Front right and rear left |
| 02 mirrored thigh | 2 | Front left and rear right |
| 03 shin | 4 | One per leg |
| 10 deck | 1 | Chassis |
| 11 battery tray | 1 | Under the deck |
| 12 guard | 1 | Above the electronics |

## Actuators and fasteners

| Part | Quantity | Notes |
|---|---:|---|
| [SG90 positional servo, 180°](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114) | 8 | One hip and one knee per leg. Check horn and screw contents before sourcing separately. |
| Double-arm servo horn | 8 | Match the output spline and 32 mm nominal horn length. |
| Servo shaft screw | 8 | One per horn, matched to the servo. |
| Servo ear screw | 16 | Two per servo. Check thread and length on the gauge. |
| Nylon cable tie | 16 | Two per horn. Target a 2.5 × 0.9 mm strap with a small head. |
| PT M2 × 8 pan-head screw for plastic | 16 | Eight for the forks, four for the tray and four for the guard. Check pilot fit on scrap. |

## Electronics and power

| Part | Quantity | Design status |
|---|---:|---|
| ESP32 DevKitC | 1 | Nominal 56 × 29 mm PCB with rear USB access. Check insulation, header height and antenna clearance. |
| Eight-channel servo distribution board | 1 | Space reserved for 32 × 11 mm with eight three-pin connectors. Pinout and current capacity remain open. |
| Wiring harness, connectors and mounting pads | 1 set | Size wiring for measured loads. Check strain relief, insulation and adhesive retention. |
| [BETAFPV LAVA 2S 450 mAh XT30 LiHV](https://www.falconshop.co.kr/shop/goods/goods_view.php?category=019003&goodsno=100089513) | 1 | Candidate pack for sizing. CAD envelope 63 × 16 × 14 mm. Requires a compatible LiHV charger. |
| Servo regulator | 1 | [UB5V-5A](https://www.falconshop.co.kr/shop/goods/goods_view.php?goodsno=100004015) supplies the 43 × 21 × 10 mm mechanical envelope only. Its listed 5.25 ± 0.5 V output can exceed the servo rating. Select and test a suitable regulator before use. |

## Physical checks before duplicating parts

- **Servo** — [Vendor reference](https://torqpro.com/product/sg90-analog/) lists 9 g and 1.8 kgf·cm stall at 4.8 V. [Seller-linked drawing](https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf) shows smaller case dimensions than the manufacturer's general specification. The model assumes 22.7 × 12.2 mm, tab span 32.2, tab pitch 27.6, shaft offset 5.5 from case centre and horn front 15 above the tab seat. Confirm actual hole positions, output axis and height, wire exit and hub diameter. The 32 mm double horn sits in a 1.65 mm deep pocket. Fit checks are in FIRST-LEG.md.
- **Structure** — Each removable fork has two vertical pilot holes spaced 29.8 mm. The deck clearance is Ø2.44 and the PT pilot is Ø1.50. Engagement is 5.0 mm in the forks and 5.4–5.6 in tray or guard bosses. Shanks follow the pilot diameter in CAD. Actual thread formation, driver clearance with wires and repeated removal require testing.
- **Battery** — Use a dummy first. The tray has 64.4 mm between end lips and 17.8 mm between side lips. The 16 mm vertical space includes two nominal 1 mm pads. Adjust soft padding for the actual pack without compression. Verify wire, balance lead and connector routing, provide strain relief, and secure the connector away from moving parts. XT30 shown as an envelope. The CAD does not establish a complete electrical installation.
- **Power** — Remain on a current-limited bench supply until regulation, transient draw of eight actuators, controller resets, battery protection, isolation and disconnect have been addressed. Do not apply raw 2S voltage to SG90s or route servo power through the ESP32. Use the [servo supplier's separate-power guidance](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114). The wiring overlay is schematic. Battery protection, fuse, charger, suitable current paths and actual harness termination still need electrical design.
- **Load** — Neutral standing knee moment from a 150 g static toe load is about 0.26 kgf·cm. The corresponding maximum in the sampled range is about 0.48 kgf·cm. Neither is a continuous rating. Inspect for heat, tooth play, loose ties, bending and sideways load. The two parallel axes enable fore–aft and vertical foot motion only. The rounded PLA tips may slip, and the walker still needs gait and stability tests.
