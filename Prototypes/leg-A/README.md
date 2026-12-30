# Q01 · Single leg · Revision A

**Bench prototype.** The standard V1 thigh and shin match these solids. The clamped hip plate does not fit the V1 deck. Use the [V1 fork](../../V1/STL/01-fork.stl) and [handed parts guide](../../V1/Assembly/) for the robot.

**Fit prototype.** One planar leg for a clamped bench test. No chassis, onboard battery or controller is required in the mechanical assembly. Use an external servo tester or controller. Physical dimensions, loaded operation and service life remain unverified.

[Open the interactive assembly](Q01-viewer.html) · [Complete STEP](models/Q01-A.step) · [First print](prints/00-fit-gauge.stl) · [CAD source](source/build.py) · [Checks](review/checks.json)

## Bench hardware

Use two SG90 positional servos, two matching double-arm horns, two shaft screws, four ear screws and four thin nylon ties. Check that each strap fits the printed slots. The nominal strap is 2.5 × 0.9 mm. Test centring and gear play before assembly.

## Check one sample before printing the full leg

The [seller-linked drawing, p. 1](https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf) gives a 22.2 × 11.8 mm case, 32.2 mm across tabs, 16 mm to the tabs and 31 mm overall. The manufacturer also lists 23 × 12.2 × 29 mm. The seller's summary uses a different ordering of dimensions. None is a measured sample. Use these provisional dimensions for comparison, in mm.

| Interface | Rev A CAD | Check on arrival |
|---|---|---|
| Case and fork | Model 22.7 × 12.2. Open fork 23.6 wide, top edge 6.5 from tab hole line. | Slide from the open end, tabs flat against front. Check wire exit behind the plate and avoid forcing the plastic. |
| Tabs | 27.6 pitch, 2 thick, 1.45 pilot holes, 5 plate thickness assumed | Measure centres, hole size and screw major and root diameters. Model has 4.5 engagement with a 6.5 under-head screw. Verify actual length and pilot in gauge scrap before tightening. |
| Output | Axis offset 5.5, horn front 15 above ear seat, assumed | Check shaft location, hub height and effective knee spacing. Spline is a smooth envelope. Retain the supplied horn and matching centre screw. |
| Double horn | [32 mm nominal reference](https://electrica.com.pk/product/sg90-micro-servo-motor/), assumed 1.6 thick. Pocket 33.2 long, 1.65 deep, 8.3 hub relief, 5.9 driver opening | Seat both arms flat in the rear pocket. Check width, hub, screw seat, centre access and absence of twist. The pocket edges carry torque. Reject a loose or rocking fit. |
| Tie retention | Four 2.05 × 3.35 slots per link. Heads outside. | Check strap thickness, clearance over the servo cap, and lock position. Ties are for bench testing. Stop if they move or stretch. |

Edit the dimensions in [build.py](source/build.py) if needed. Reprint the gauge and rerun the checks after changes. Uniform scaling changes screw spacing and pocket sizes together.

## Print and assemble

1. Print only [00 fit gauge](prints/00-fit-gauge.stl) first. All STL files use mm, flat face down, 100% scale. Suggested starting point for a typical FDM machine is PLA, 0.2 mm layers, 0.4 mm nozzle, four walls, 35% infill and no supports. Check the table above. The gauge combines both interfaces for independent tests. It stays off the robot.
2. After fit checks, print one each of [01 hip plate](prints/01-hip.stl), [02 thigh](prints/02-thigh.stl) and [03 shin](prints/03-shin.stl). Identify front by the flat side on the moving links. Both motors face out. The hip is a test plate with four Ø3.4 fixture holes on a 42 × 9 pattern.
3. Slide the cases up into the forks. The shafts sit left of the case centres when viewed from the front. Route leads behind the plates. Use the two supplied tab screws per servo from the front. Stop if the fork splits, spreads or the threads slip.
4. Centre each motor unloaded with a tester. Disconnect power before fitting the horns. Place one double horn in each rear pocket with its splined socket facing the motor. Thread a tie through each slot pair over the arm, latch on the front face, pull snug and trim. Keep the centre hole open.
5. Set the thigh about 22° to the right of vertical, then press its horn straight onto the hip spline. Use the supplied centre screw through the access hole. Fit the shin bent back 44° relative to the thigh and repeat. Use nearest spline teeth and calibrate offsets. The displayed angles describe link positions, not servo commands.
6. Clamp the stationary hip plate securely without pinching the body or cables. The leads in CAD show only exit directions. Give the moving lead a loose service loop behind the mechanism, with strain relief on the fixture. Check clearance through the full sweep. Keep hands clear when powered.

## Will it work?

At the illustrated stance the toe centre sits about 81.6 mm below the hip. It lies almost under the hip, so the knee does most of the work against a vertical load. A 150 g equivalent load represents half the proposed 300 g robot weight. It gives roughly 0.26 kgf·cm at the knee. A 46 mm horizontal shin under the same load would need 0.69 kgf·cm. The latter pose lies outside the proposed test range.

This calculation uses vertical foot force times horizontal offset. The ground contact is directly below the centre of the rounded tip on a flat surface. There is no continuous torque specification here. Leg weight, accelerations, traction and impact alter the result. Both shafts face out, giving an 18.35 mm step between the link planes. Side loads on the small output bearings and flex in the fork need physical testing. This mounting arrangement is provisional for the bench.

Use a regulated 4.8 V servo supply with current limiting and sufficient transient capacity for the pair. Share ground with the signal controller and verify the pinout. Keep motor power separate from the board's logic supply. [Eduino wiring guidance](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114) covers the signal, ground and power leads. No battery or live wiring is part of this CAD.

Start with small unloaded moves. Confirm direction and neutral, then increase travel slowly. With the fixture secured, press the foot against a scale in the illustrated stance and try brief 50 g, 100 g and 150 g readings. Use a compliant pad and avoid driving against a rigid stop. Record voltage under load, current, heat, position drift and backlash. Stop for persistent buzzing, heating, voltage sag, lost motion or shifting ties. Only proceed to repeated slow strokes after the short test passes. This is a screening test for one leg. Four-leg walking still needs traction, balance and a power budget.

## Rebuild

From Quadruped, create a Python 3.12 environment with `uv venv --python 3.12 .venv`, then run `uv pip install -r Prototypes/leg-A/source/requirements.txt`. Copy `Prototypes/leg-A/source/package.json` into `.render/` and run `npm install --prefix .render`. Run `sh Prototypes/leg-A/source/verify.sh`. Set CHROME to a Chromium executable to also run the local viewer smoke test. The bundled HTML opens offline without these tools.

## Verification scope

- All four STL meshes are single closed volumes. STEP re-import returned 27 solids. Printed-part volume corresponds to approximately 15.5 g at 1.24 g/cm³ if fully solid, excluding the gauge, motors, cables and hardware.
- [Motion results](review/checks.json) cover 143 discrete pairs at 2° spacing, hip 12–32° and relative knee −56 to −32°. No rigid overlaps found. A Ø4.6 mm driver was checked at screw installation. At 150 g on the sampled grid, the maximum estimated hip and knee torques are 0.35 and 0.48 kgf·cm respectively.
- [Assembly results](review/assembly-checks.json) sample the rigid approach paths in the viewer at 161 points with linear progress along each segment. No rigid overlaps found. The animation eases the timing. The ties appear already closed. Their flex, threading and ratchet internals are omitted. Wires show only the first 23 mm. Full harness, plugs, external electronics and fixture are outside the model.
- Screw threads, actual case details and spline teeth are simplified. Nominal screw shanks follow the pilot diameter for the clearance checks. A sampled check cannot establish continuous clearance, clamping force, bearing life or strength of a printed part.
