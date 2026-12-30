# V1 · First leg · Front right

**Use the V1 hip fork.** The old Q01 bench plate has different mounting holes. The V1 fork attaches to the new deck with two screws. It can also be held in a soft-jaw fixture for a bench test.

[Front-right leg STEP](../CAD/STEP/FR-leg.step) · [Leg preview](review/leg.png) · [First-leg plates](../Printing/Legacy/Alternatives/First-leg) · [Individual slices](../Printing/Legacy/Alternatives/Individual)

## Optional bench test

For the four-leg AA build use the [full plates](../Printing/). These earlier single-leg jobs have no brims and duplicate parts on the full leg plate. Reslice the editable project for the current adhesion settings.

| Plan | File or sequence | Bambu estimate |
|---|---|---|
| First print without servos | [A1 · one leg and a fit gauge](../Printing/Legacy/Alternatives/First-leg/A1-leg-FR-plus-gauge_P2S_PLA.gcode.3mf) | 50 min · 17.62 g |
| Test with servos on hand | [S-00 · gauge](../Printing/Legacy/Alternatives/Individual/S-00-gauge_P2S_PLA.gcode.3mf), then [A2 · leg only](../Printing/Legacy/Alternatives/First-leg/A2-leg-FR-only_P2S_PLA.gcode.3mf) if it fits | 19 min + 38 min · 17.61 g |
| Replace an individual part | Use the corresponding S file below | One part per job |

A1 includes the parts in both S-00 and A2. The gauge stays off the robot. Allow extra time for setup, inspection, cooling and removal.

| Part | Source mesh | Individual P2S slice | Time |
|---|---|---|---:|
| Hip fork | [01 STL](../STL/01-fork.stl) | [S-01](../Printing/Legacy/Alternatives/Individual/S-01-fork_P2S_PLA.gcode.3mf) | 14 min |
| Thigh with knee mount | [02 STL](../STL/02-thigh.stl) | [S-02](../Printing/Legacy/Alternatives/Individual/S-02-thigh_P2S_PLA.gcode.3mf) | 21 min |
| Shin with rounded tip | [03 STL](../STL/03-shin.stl) | [S-03](../Printing/Legacy/Alternatives/Individual/S-03-shin_P2S_PLA.gcode.3mf) | 18 min |
| Optional gauge | [00 STL](../STL/00-gauge.stl) | [S-00](../Printing/Legacy/Alternatives/Individual/S-00-gauge_P2S_PLA.gcode.3mf) | 19 min |

## At the printer

These files target the [Bambu Lab P2S](https://blog.bambulab.com/the-icon-redefined-meet-the-p2s-a-completely-reengineered-version-of-the-ultra-productive-p1-series/) with **standard-flow 0.4 mm nozzle, textured PEI plate, Bambu PLA Basic 1.75 mm**. Check the physical printer, nozzle, sheet and spool. If any differ, open the matching .3mf in Editable and reslice with the correct profiles. Never run these machine files on a P1S, H2S, Cubicon or other printer.

Use 100% scale, 0.20 mm layers, four walls, five top and bottom layers, 35% gyroid, no supports or brim. The flat face of each link goes on the bed. Keep the horn pockets up. The fork prints flat face down with two mounting bosses up. Inspect the first layer and let the plate cool before removing parts. These are fit prototypes.

The local Bambu Studio 02.09.02.62 CLI logged an “Invalid T command (T65535)” diagnostic for the vendor end-of-print unload block. It also returned success and no plate warnings. The preflight verified that block against the stock P2S profile and found no other T command or filament changes. The exported plate model ID was filled from Bambu's machine definition where blank. G-code was left byte-identical to the slicer output, including its original checksum. Verify bed adhesion on the actual printer.

## Bench assembly

Gather two [Eduino D-61 SG90 positional servos](https://m.eduino.kr/product/detail.html?cate_no=27&display_group=1&product_no=114), two stock double-arm horns, two centre screws, four servo mounting screws and four small ties. The 360° speed-control version is unsuitable. The first leg needs two PT M2 × 8 screws only when attached to the deck.

1. Check the gauge against both servos. Look for a free case fit in the 23.6 mm fork, 27.6 mm tab pitch and a flush 32 mm double arm in the 33.2 × 1.65 mm recess. Check tie fit through 2.05 × 3.35 mm slots. Confirm 1.45 mm pilots against the supplied screws on scrap. The gauge tests the motor fit. Check the two separate 1.50 mm chassis pilots on the actual fork.
2. Slide the motors into the open ends of the fork and thigh with the mounting ears on the front faces. Leave the leads behind the brackets. Seat both ear screws by hand. Centre the motors unloaded using an external tester, then disconnect power.
3. Fit a double horn to the rear of each link with its socket facing the servo. Use two small ties per horn, heads on the front. Snug evenly, trim and confirm that the straps clear the servo casing. Reject any loose or rocking fit.
4. With the front of the robot toward the right, angle the thigh 22° forward of vertical and the shin 44° back relative to the thigh. Press straight onto the nearest spline positions while supporting each servo. Install the supplied centre screws through the round openings. Calibrate offsets later.
5. Secure the fork, keep the joints clear and test small unloaded movements with a suitable current-limited servo supply. Keep the battery disconnected. Watch for binding, loose ties and hot or noisy servos. Check fit under load before duplicating the leg. None of the hardware dimensions have been measured on this batch.
