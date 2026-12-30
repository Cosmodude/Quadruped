# P2S · Bambu PLA Basic

For a complete sliding AA robot, print each of these plates once. The optional [fit gauge](../STL/00-gauge.stl) is separate. The remaining folders contain alternatives.

| Plate | Contents | Time | PLA | Preview |
|---|---|---:|---:|---|
| [01 Body](AA-full/01_AA-body_P2S_PLA.gcode.3mf) | Deck, guard, fixed rail and sliding drawer | 4 h 12 min | 89.28 g | [View](AA-full/01_AA-body.png) |
| [02 Legs](AA-full/02_Four-legs_P2S_PLA.gcode.3mf) | Four forks, four thighs and four shins, including both mirrored pairs | 3 h 04 min | 54.21 g | [View](AA-full/02_Four-legs.png) |
| **Total** | **16 parts** | **7 h 17 min** | **143.49 g** | |

[Editable projects](AA-full/Editable/) · [Slicer estimates](AA-full/jobs.json) · [Verification and checksums](AA-full/preflight.json)

## Before printing

- Match **Bambu Lab P2S, 0.4 mm standard-flow nozzle, textured PEI and Bambu PLA Basic**. For a different setup, open the editable project and reslice with the correct profiles.
- Use 100% scale. Both plates use 0.20 mm layers, four walls, five top and bottom layers, 35% gyroid, no supports, and 6 mm outer brims with 0.1 mm separation from the models. Printing temperatures are 220 °C nozzle and 55 °C bed. Startup temperatures vary.
- Clean and dry the plate, run bed leveling and watch the first layer at 20 mm/s walls and 25 mm/s infill. Check both tips of every fork. Stop if lines lift, drag or build up on the nozzle.
- Let the bed cool, then clean all brim remnants from the guides, latch, screw holes and mating edges. [Test the empty drawer](../Assembly/AA-slide/) before adding cells.

Bambu Studio reported no plate warnings. Its CLI logged T65535 in the stock AMS unload block. The checks matched the machine scripts to the preset and verified the source meshes, checksums and a first-layer brim on all 16 parts. Minimum gaps between first-layer bounding boxes including brims are 17.31 mm for the body and 13.83 mm for the legs. Adhesion and fit need physical testing.

## Other jobs

- [AA repair](AA-repair/) prints just the rail, drawer and **one standard fork**. Use it for an existing chassis. It duplicates three parts of the full build.
- [Original full build](Legacy/Original-full/) uses tray 11. [Alternative jobs](Legacy/Alternatives/) include individual parts, the gauge and earlier grouped plates. These older files omit the brims.
- [Screw-on AA case](Legacy/AA-screw/) uses parts 13 and 14 and a standard fork. It requires four additional screws.
