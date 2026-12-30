# Quadruped V1 · Land walker

[Interactive 3D model and assembly sequence](V1-viewer.html) · [First leg and print instructions](FIRST-LEG.md) · [Bill of materials](../../BOM.md) · [First motion test](GAIT.md)

**AA build** · [Complete STEP](../CAD/STEP/Quadruped-V1-AA-slide.step) · [Drawer animation](AA-slide/Assembly.html) · [Print plates](../Printing/)

![V1 in neutral stance](review/overview.png)

**Mechanical fit prototype.** The goal is a short, slow walk on level ground. The CAD includes all four leg assemblies, eight SG90 envelopes, the removable deck and guard, a sliding AA cartridge and electronics envelopes. The first milestone is to test one real leg. No waterproofing, thrusters, walking firmware or powered testing is included.

## Dimensions and controls

The deck is 124 × 66 mm. Overall at 22° hip angle and 44° relative knee bend, the robot is 151.9 mm long, 146.1 mm wide and 125.4 mm tall. Hip height is 87.0 mm. The four output axes at the hips form a 72 × 66 mm rectangle. The rounded feet stand about 69 mm apart front to rear and 134 mm across, measured between centres. The compact folded stance keeps the tips close to the hip axes. Allow at least 163.1 × 146.1 × 128.4 mm for the sampled poses, plus room for wiring and movement.

Open the downloaded HTML in a WebGL browser. Drag to orbit, scroll to zoom. Use **One leg** to isolate the front right. Use **Assembly** to play or scrub the 13 stages. Remove the guard and show routes to inspect wiring. The overlay illustrates routing only. The overall size shown in the viewer is for neutral stance. The angle sliders update all legs together for clearance inspection. They do not simulate a gait.

## Build the sliding AA version

1. [Print the body and legs](../Printing/). Check one servo, horn and cable path with the [leg guide](FIRST-LEG.md).
2. Mount the four leg modules under the deck using two PT M2 × 8 screws per fork from above. Point the guard chevron forward. The knees bend away from the body centre.
3. Plan the [electronics](../Electronics/) and route the leads with slack at each knee. Install the guard and its four screws before fitting the rail. Keep power disconnected.
4. [Mount the sliding cartridge](AA-slide/). Check the latch with the empty drawer before adding the holder. [See the drawer aligned with the guides](review/assembly-12.25.png). Verify the loaded clearance and retention over a padded surface.
5. Follow the [suspended motion test](GAIT.md) before applying weight.

| Position | Fork | Thigh | Shin |
|---|---|---|---|
| Front right and rear left | 01 | 02 | 03 |
| Front left and rear right | 01 mirror | 02 mirror | 03 |

The fork is symmetric across its centreline. Its mirror is included for consistent pairing with the handed thigh. Determine the front from the chevron on the guard. Knees bend away from the body centre. The shin and the two ties at each horn are common to all corners.

## Verification

- [CAD checks](review/checks.json) found no rigid overlap in 143 sampled joint poses. The complete STEP reimported with 147 solids.
- [Assembly checks](review/assembly.json) sampled 261 states, including driver access. The [cartridge checks](AA-slide/fit.json) cover the slide path and estimate latch clearance separately.
- [Print checks](../Printing/AA-full/preflight.json) cover the full two-plate build. The physical fit, wiring, latch durability and loaded gait require bench tests.

See the [CAD build instructions](../CAD/) to regenerate the files.
