# Quadruped V1 · Land walker

[Interactive 3D model and assembly sequence](V1-viewer.html) · [Original STEP](../CAD/STEP/Quadruped-V1.step) · [First leg and print instructions](FIRST-LEG.md) · [Bill of materials](../../BOM.md) · [First motion test](GAIT.md)

**Current AA build** · [Complete STEP](../CAD/STEP/Quadruped-V1-AA-slide.step) · [Drawer animation](AA-slide/Assembly.html) · [Print plates](../Printing/)

![V1 in neutral stance](review/overview.png)

**Mechanical fit prototype.** The goal is a short, slow walk on level ground. The CAD includes all four leg assemblies, eight SG90 envelopes, the removable deck and guard, an underslung battery tray and electronics envelopes. The first milestone is to test one real leg. No waterproofing, thrusters, walking firmware or powered testing is included.

## Dimensions and controls

The deck is 124 × 66 mm. Overall at 22° hip angle and 44° relative knee bend, the robot is 151.9 mm long, 146.1 mm wide and 125.4 mm tall. Hip height is 87.0 mm. The four output axes at the hips form a 72 × 66 mm rectangle. The rounded feet stand about 69 mm apart front to rear and 134 mm across, measured between centres. The compact folded stance keeps the tips close to the hip axes. Allow at least 163.1 × 146.1 × 128.4 mm for the sampled poses, plus room for wiring and movement.

Open the downloaded HTML in a WebGL browser. Drag to orbit, scroll to zoom. Use **One leg** to isolate the front right. Use **Assembly** to play or scrub the 13 stages. Remove the guard and show routes to inspect wiring. The overlay illustrates routing only. The overall size shown in the viewer is for neutral stance. The angle sliders update all legs together for clearance inspection. They do not simulate a gait.

## Build the sliding AA version

1. [Print the body and legs](../Printing/). Check one servo, horn and cable path with the [leg guide](FIRST-LEG.md).
2. Mount the four leg modules under the deck using two PT M2 × 8 screws per fork from above. Point the guard chevron forward. The knees bend away from the body centre.
3. Plan the [electronics](../Electronics/) and route the leads with slack at each knee. Install the guard and its four screws before fitting the rail. Keep power disconnected.
4. [Mount the sliding cartridge](AA-slide/). Check the latch with the empty drawer before adding the holder. Verify the loaded clearance and retention over a padded surface.
5. Follow the [suspended motion test](GAIT.md) before applying weight.

| Position | Fork | Thigh | Shin |
|---|---|---|---|
| Front right and rear left | 01 | 02 | 03 |
| Front left and rear right | 01 mirror | 02 mirror | 03 |

The fork is symmetric across its centreline. Its mirror is included for consistent pairing with the handed thigh. Determine the front from the chevron on the guard. Knees bend away from the body centre. The shin and the two ties at each horn are common to all corners.

## Original lithium version

The [original assembly viewer](V1-viewer.html) shows tray 11 and the lithium pack. For this variant, install a dummy pack, pads and tray under the deck with four screws. Verify connector access and wiring clearance. See the [hardware checks](../../BOM.md) before commissioning.

## Original build verification

- [Geometry](review/checks.json) covers 143 angle pairs between 12° and 32° hip, 32° and 56° knee bend, sampled every 2°. No rigid overlap was detected. Moving parts stayed in their own quadrants. The STEP file re-imported with 151 solids. All nine distinct STL files passed single-volume mesh checks.
- [Assembly](review/assembly.json) samples 261 states with reflected paths shared by diagonal legs. A straight 4.6 mm driver envelope was checked at installation. Ties appear closed. Threads, spline teeth, wire bending and electronic component details are simplified. Long cable runs exist only as explanatory curves in the viewer. No test establishes continuous clearance, servo life, balance, traction or walking performance.
- [Slice summary](review/slicing.json) and [preflight](review/preflight.json) cover 17 alternative and individual jobs. Bambu Studio produced each slice from its editable project. See [printer notes](FIRST-LEG.md) for the stock unload diagnostic.


For the AA conversion see the [slide checks](AA-slide/fit.json) and [full plate preflight](../Printing/AA-full/preflight.json). Rebuild instructions are in [CAD](../CAD/).
