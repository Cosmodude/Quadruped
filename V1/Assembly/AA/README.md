# V1 · Removable four-AA case

Use the existing V1 deck. Replace part 11 and its lithium pack with the bridge, a purchased four-cell holder and the removable lower tray. The AA variant has 16 printed parts in total. This is a fit prototype for a dry walker.

[Assembly animation](Assembly.html) · [Complete STEP](../../CAD/STEP/Quadruped-V1-AA.step) · [Fit results](fit.json)

![Exploded view of the bridge, four-cell holder, lower tray and fasteners](exploded.png)

For tool-free changes use the [sliding cartridge](../AA-slide/) instead of parts 13 and 14.

## Print once

[Combined P2S slice](../../Printing/Legacy/AA-screw/AA-case-and-01-fork_P2S_PLA.gcode.3mf) · [Editable Bambu Studio project](../../Printing/Legacy/AA-screw/Editable/AA-case-and-01-fork_P2S_PLA.3mf) · [Plate preview](../../Printing/Legacy/AA-screw/AA-case-and-01-fork.png)

| Part | Count | Function |
|---|---:|---|
| [13 bridge STL](../../STL/13-AA-bridge.stl) · [STEP](../../CAD/STEP/13-AA-bridge.step) | 1 | Joins the deck using its 40 × 25 mm hole pattern. |
| [14 tray STL](../../STL/14-AA-tray.stl) · [STEP](../../CAD/STEP/14-AA-tray.step) | 1 | Locates the holder. Tabs face the bridge. |
| [01 standard fork STL](../../STL/01-fork.stl) | 1 | Replacement front-right or rear-left hip fork. Use the [leg guide](../FIRST-LEG.md). |

This plate assumes the standard fork. If the mirrored one is needed, substitute [01 mirrored](../../STL/01-fork-mirror.stl) in the editable project and reslice. Leave the original full-build plates unchanged.

Bambu Lab P2S, 0.4 mm standard-flow nozzle, textured PEI, Bambu PLA Basic. Layer height 0.20 mm, four walls, 35% gyroid, no supports. The slicer estimates 1 h 39 min and 29.63 g including brims. First-layer object boxes including brims have at least 38.8 mm of separation. Each part has a 6 mm outer brim with a 0.1 mm gap. First-layer speeds are 20 mm/s for walls and 25 mm/s for infill. Printing temperatures are 220 °C nozzle and 55 °C bed. Startup nozzle temperatures vary.

Clean and dry the plate, run bed leveling and watch the complete first layer, especially the two ends of the fork. Stop if lines curl, move or collect on the nozzle. Let the parts cool, remove brims, and inspect the pilot holes and mating faces. Check the sliced preview on the intended printer profile. The Bambu Studio CLI returned success and no plate warnings. It also logged the existing T65535 diagnostic for the stock AMS unload command. Machine scripts and G-code are unchanged from Studio.

## Required hardware and fit

- One [DeviceMart 12784583 four-AA holder](https://www.devicemart.co.kr/goods/view?no=12784583), a flat four-cell series holder with a 5.5 × 2.1 mm barrel plug. The [listing](https://www.devicemart.co.kr/goods/view_contents?no=12784583&setMode=pc&zoom=1) specifies 58 × 64 × 16 mm.
- Eight PT M2 × 8 pan-head plastic-tapping screws for this case. Reuse the four tray screws if available and add four. Full AA robot total is 20 PT screws, including eight fork screws and four guard screws. Check the 1.50 mm pilots on scrap first. CAD uses 4 mm diameter heads, 1.38 mm high, and 2.48 mm printed clearance holes.
- Four matched AA cells for a later powered test. The printed parts provide mechanical retention only. Try a thin insulating shim if the holder rattles. Keep all pads off the terminals.

## Install with power disconnected

1. Finish the guard screws before installing the case. Turn the supported robot upside down. Remove the old tray, pads and pack if fitted.
2. Fit the bridge flat against the deck bosses, pillars pointing away from the deck. Seat four screws in the recessed holes. Confirm the heads stay below the contact surface. Use a hand driver.
3. Test the empty holder. Its long axis runs front to back and its open face points toward the deck. Check maximum loaded dimensions including contact protrusions against 65.6 × 59.6 × 17.6 mm. Route the lead through an open corner or between the rear pillars. Keep the plug outside the case.
4. Fit the lower tray with tabs toward the holder. The tray must seat on all four pillars without compressing the cells. Attach the other four screws. Leave the pack disconnected. Verify retention, cable slack, exit clearance, balance and leg motion under a catch support. Remove only the lower tray for cell changes.
5. Test one supported leg on a suitable supply before testing the added mass. The holder's current rating and eight-servo load are unverified. Check voltage, polarity, protection and distribution separately. Power the ESP32 through USB during bench testing. Do not route the raw AA pack into its power pins.

## Validation and rebuild

The full STEP uses a solid holder envelope. The offline animation isolates the mount and shows representative cells and a loose lead. Wire routing, cell retention, connector fit, installation torque and printed strength need physical checks. The original top-side electronics remain size references. The AA model omits the lithium regulator and XT30. There is no provision for a specific PCA9685 board.

The underside fasteners clear the ground by about 56 mm at neutral. The moving parts clear the case laterally by at least 3.55 mm over the 143 sampled hip and knee combinations. Translation checks use 0.5 mm increments and a 4.6 mm driver envelope. These results exclude loose wiring and deformation.

From the repo root use the [V1 environment](../../CAD/) and run these commands in order. Slicing uses the installed macOS Bambu Studio profiles.

```sh
.venv/bin/python V1/CAD/source/aa_case.py
node V1/CAD/source/aa_view.cjs
.venv/bin/python V1/CAD/source/aa_slice.py
```
