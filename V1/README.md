# Quadruped V1 · Land walker

[Interactive 3D model and assembly sequence](V1-viewer.html) · [Full STEP](models/Quadruped-V1.step) · [First leg and print instructions](FIRST-LEG.md) · [Bill of materials](HARDWARE.md) · [First motion test](GAIT.md)

![V1 in neutral stance](review/overview.png)

**Mechanical fit prototype.** The goal is a short, slow walk on level ground. The CAD includes all four leg assemblies, eight SG90 envelopes, the removable deck and guard, an underslung battery tray and electronics envelopes. The first milestone is to test one real leg. No waterproofing, thrusters, walking firmware or powered testing is included.

## Dimensions and controls

The deck is 124 × 66 mm. Overall at 22° hip angle and 44° relative knee bend, the robot is 151.9 mm long, 146.1 mm wide and 125.4 mm tall. Hip height is 87.0 mm. The four output axes at the hips form a 72 × 66 mm rectangle. The rounded feet stand about 69 mm apart front to rear and 134 mm across, measured between centres. The compact folded stance keeps the tips close to the hip axes. Allow at least 163.1 × 146.1 × 128.4 mm for the sampled poses, plus room for wiring and movement.

Open the downloaded HTML in a WebGL browser. Drag to orbit, scroll to zoom. Use **One leg** to isolate the front right. Use **Assembly** to play or scrub the 13 stages. Remove the guard and show routes to inspect wiring. The overlay illustrates routing only. The overall size shown in the viewer is for neutral stance. The angle sliders update all legs together for clearance inspection. They do not simulate a gait.

## First print with a leg and chassis

For a print under two hours choose **D4**. The three leg parts and the chassis deck let you check the actual fork mounting and wire clearance. Check the machine, sheet and spool against the [P2S instructions](FIRST-LEG.md). Inspect the motor fit in the actual prints before committing to the other legs. A separate gauge is optional.

| Choose one first plate | Pieces on plate | Print time | PLA | Remaining jobs after a successful fit test |
|---|---|---:|---:|---|
| [D4](P2S-PLA/Leg-and-body/D4-leg-deck_P2S_PLA.gcode.3mf) | Leg and deck | 1 h 33 min | 37.67 g | B2 and [C2](P2S-PLA/Body/C2-tray-guard_P2S_PLA.gcode.3mf) |
| [D1](P2S-PLA/Leg-and-body/D1-leg-deck-gauge_P2S_PLA.gcode.3mf) | Leg, deck and gauge | 1 h 45 min | 42.53 g | B2 and C2 |
| [D2](P2S-PLA/Leg-and-body/D2-leg-deck-tray-gauge_P2S_PLA.gcode.3mf) | Leg, deck, tray and gauge | 1 h 56 min | 48.41 g | B2 and [C3](P2S-PLA/Body/C3-guard-only_P2S_PLA.gcode.3mf) |
| [D3](P2S-PLA/Leg-and-body/D3-leg-body-gauge_P2S_PLA.gcode.3mf) | Leg, all three body parts and gauge | 2 h 44 min | 72.66 g | [B2](P2S-PLA/Other-legs/B2-remaining-three_P2S_PLA.gcode.3mf) only |

These are alternatives. Skip A1, A2 and C1 if you print a D plate. C2 contains the tray and guard, C3 just the guard. [Editable projects](P2S-PLA/Leg-and-body/Editable) are included for reslicing. Estimates exclude extra setup and cooldown.

## Alternative sequence starting with the leg alone

1. Start with [A1](P2S-PLA/First-leg/A1-leg-FR-plus-gauge_P2S_PLA.gcode.3mf) for the front right and gauge. See the [first-leg guide](FIRST-LEG.md) for the separate gauge option and machine checks. The previous Q01 fixture plate will not bolt to V1.
2. After confirming fit, print [B2](P2S-PLA/Other-legs/B2-remaining-three_P2S_PLA.gcode.3mf) **once** for the other three legs, about 1 h 38 min and 38.26 g. [B1](P2S-PLA/Other-legs/B1-leg-FL-or-RR_P2S_PLA.gcode.3mf) is an alternative single mirrored leg, about 38 min and 12.75 g. Skip B1 when using B2.
3. Check the electronics envelopes, tray dimensions and screw pilot sizes before printing [C1](P2S-PLA/Body/C1-body_P2S_PLA.gcode.3mf), about 2 h 1 min and 55.05 g. This plate holds the deck, tray and guard.

A1 + B2 + C1 totals **4 h 29 min and 110.93 g** including the spare gauge. These are three separate jobs with additional setup and removal time. The complete print set consists of 15 working pieces plus the gauge. Filament consumption includes printer overhead. Final robot mass and battery runtime are unknown.

| Position | Fork | Thigh | Shin |
|---|---|---|---|
| Front right and rear left | 01 | 02 | 03 |
| Front left and rear right | 01 mirror | 02 mirror | 03 |

The fork is symmetric across its centreline. Its mirror is included for consistent pairing with the handed thigh. Determine the front from the chevron on the guard. Knees bend away from the body centre. The shin and the two ties at each horn are common to all corners.

## Assembly order

Follow the [leg guide](FIRST-LEG.md) for stages 1–5. Bring each complete module up under the deck with the leads inward. Drive two PT M2 × 8 screws per module from above. Fit a dummy pack and pads from underneath, then the tray with four more screws from below. Check the wire exit and access to the disconnect. Fit the controller, regulator and distribution board on insulating pads. Route leads through the paired slots, providing slack at each moving knee. Check the harness before adding the guard from above and its four screws from below. Keep power isolated. The [hardware record](HARDWARE.md) identifies the checks still needed before operation.

## Verification

- [Geometry](review/checks.json) covers 143 angle pairs between 12° and 32° hip, 32° and 56° knee bend, sampled every 2°. No rigid overlap was detected. Moving parts stayed in their own quadrants. The STEP file re-imported with 151 solids. All nine distinct STL files passed single-volume mesh checks.
- [Assembly](review/assembly.json) samples 261 states with reflected paths shared by diagonal legs. A straight 4.6 mm driver envelope was checked at installation. Ties appear closed. Threads, spline teeth, wire bending and electronic component details are simplified. Long cable runs exist only as explanatory curves in the viewer. No test establishes continuous clearance, servo life, balance, traction or walking performance.
- [Slice summary](review/slicing.json) and [preflight](review/preflight.json) cover 17 alternative and individual jobs. Bambu Studio produced each slice from its editable project. See [printer notes](FIRST-LEG.md) for the stock unload diagnostic.

## Rebuild on this Mac

From the Quadruped directory, use Python 3.12 with the packages in source/requirements.txt. Install the dependencies in source/package.json into ../.render relative to V1. Run the following from Quadruped. CAD checks use the final files produced by robot.py. Slicing requires Bambu Studio and its P2S profiles.

```sh
.venv/bin/python V1/source/robot.py
.venv/bin/python V1/source/check.py
.venv/bin/python V1/source/stages.py
.venv/bin/python V1/source/timeline.py
node V1/source/bundle.cjs
python3 V1/source/slice.py
python3 V1/source/preflight.py
```

For viewer smoke tests set CHROME to the local Chromium executable and run `node V1/source/test.cjs`.
