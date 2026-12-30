# V1 · Slide-out AA cartridge

Two printed parts replace tray 11. Reuse the V1 deck and its four tray screws. The ribbed release pad is offset so a finger can stay clear of the drawer catch. No tools are needed for cell changes.

[Open the animation offline](Assembly.html) · [Full robot STEP](../../CAD/STEP/Quadruped-V1-AA-slide.step) · [CAD checks](fit.json)

![Rear latch in red, fixed rail in teal and drawer in amber](preview.png)

## Repair plate

For a new build use the [two full plates](../../Printing/). The job below replaces the cartridge and one standard fork.

[Combined P2S slice](../../Printing/AA-repair/AA-slide-and-01-fork_P2S_PLA.gcode.3mf) · [Editable plate](../../Printing/AA-repair/Editable/AA-slide-and-01-fork_P2S_PLA.3mf) · [Preview](../../Printing/AA-repair/AA-slide-and-01-fork.png)

| Print one each | Files | Orientation |
|---|---|---|
| 15 rail and integral latch | [STL](../../STL/15-AA-rail.stl) · [STEP](../../CAD/STEP/15-AA-rail.step) | Flat deck face on bed |
| 16 drawer | [STL](../../STL/16-AA-drawer.stl) · [STEP](../../CAD/STEP/16-AA-drawer.step) | Vented floor on bed |
| 01 standard hip fork | [STL](../../STL/01-fork.stl) | Front right or rear left. For the other corners substitute the [mirror](../../STL/01-fork-mirror.stl) and reslice. |

**Fit prototype.** Bambu Lab P2S, 0.4 mm standard flow, textured PEI and Bambu PLA Basic. Estimated 2 h 5 min and 41.97 g. Print at 100%, 0.20 mm layers, four walls, five top and bottom layers, 35% gyroid, supports off. Print temperatures are 220 °C nozzle and 55 °C bed. Startup temperatures vary.

Each object has a 6 mm outer brim with a 0.1 mm gap. First layer speeds are 20 mm/s for walls and 25 mm/s for infill. Minimum separation between first-layer bounding boxes is 37.56 mm. Clean and dry the plate, level the bed and watch the entire first layer, especially both tips of the fork. Stop for lifting lines or buildup on the nozzle. After cooling, clear all brim remnants from the latch slots, bevels and screw seats.

## Install once

1. Disconnect power. Fit the guard screws first. Remove the previous tray, pack and pads. Skip the earlier screw-on parts 13 and 14.
2. Seat part 15 against the four bosses under the deck, with the tab pointing rearward. Hand tighten four PT M2 × 8 mm pan-head screws for plastic into the 40 × 25 mm pattern. Check that the heads sit inside the recesses. CAD assumes Ø4 × 1.38 mm heads, Ø2.48 mm clearance holes and Ø1.50 mm pilots. Test the pilot size on scrap first.
3. Try the drawer empty. Keep the ribbed grip toward you at the rear. Slide both beveled edges into the guides. Stop with about 14 mm to go. Press the offset tab toward the deck just enough for the lug to clear. Slide to the front stop, lower the drawer and release the tab. Gently pull to confirm it catches.
4. Cycle it ten times before loading. Stop if the tab sticks, whitens, cracks, fails to return fully or needs force. Check the holder with the lead disconnected, then repeat over a padded surface with the loaded weight. Check leg swing, wire slack and balance before walking.

## Change cells

1. Power off, unplug the holder and support the drawer. Press the ribbed tab toward the deck. Lift the drawer very slightly and pull its grip back about **14 mm** until the lug passes the latch.
2. Release the tab and move your finger away. Slide the drawer straight out the rear. Lift out the holder and follow its polarity markings to replace the cells.
3. Place the holder open side up with its 64 mm dimension front to back. Route the lead over the rear rim opposite the tab. Leave the barrel plug outside. Slide it in as above and recheck the latch. Secure slack clear of the legs.

## Fit and sourcing record

The [DeviceMart 12784583 holder](https://www.devicemart.co.kr/goods/view?no=12784583) is a flat four-AA series holder with a 5.5 × 2.1 mm barrel plug. The [seller dimensions](https://www.devicemart.co.kr/goods/view_contents?no=12784583&setMode=pc&zoom=1) are 64 × 58 × 16 mm in installation order. No separate spring or latch hardware is required.

Measure the actual loaded holder including spring ends and terminals against **65.6 × 59.4 × 17.8 mm** of nominal space. Allow for the slight lift needed to slide it. Verify the lead can exit without a sharp bend, rubbing or pressure on the cells. The animation uses representative cells and lead geometry. The STEP uses a holder envelope. Top electronics are placeholders. This mechanical conversion omits the lithium pack, XT30 and regulator. It does not qualify the AA supply, protection or wiring for the ESP32 or eight servos.

The CAD checks cover a 110 mm withdrawal, a 4.6 mm driver, screw access, a 15 mm finger envelope, an assumed wire path, both stops and a 0.5 mm side gap per guide. Neutral ground clearance is 53.39 mm. The smallest lateral gap to moving leg parts was 1.45 mm in 143 sampled poses. The catch overlaps by 2.1 mm. A simple beam estimate predicts 0.78 mm release clearance with 5.6 mm tab travel and 0.45 mm drawer lift. These are design values. Printing error, twist under off-centre pressure, creep, fatigue, impact and loaded retention need physical testing.

## Rebuild

Use the [V1 environment](../../CAD/) and the installed macOS Bambu Studio profiles. The [slice checks](../../Printing/AA-repair/verified.json) passed with no plate warnings. Studio logged a T65535 diagnostic at its stock AMS unload command. The machine scripts and generated G-code are unchanged. Review the plate preview for the target machine before printing.

```sh
.venv/bin/python V1/CAD/source/aa_slide.py
node V1/CAD/source/aa_slide_view.cjs
.venv/bin/python V1/CAD/source/aa_slide_slice.py
```
