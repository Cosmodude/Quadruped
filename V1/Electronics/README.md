# Controller and servo power

[Parts list](BOM.csv) · [Full BOM](../../BOM.md) · [Mechanical checks](../Assembly/)

| Part | Role | Check before assembly |
|---|---|---|
| ESP32 DevKitC | Main controller | Verify the board variant, GPIO assignments, USB access and header height. |
| PCA9685 VLT-MD032 | Generates servo signals over I²C | Connect SDA, SCL, logic supply and ground. Confirm header labels and logic voltage. The 32 × 11 mm placeholder in CAD requires a revised mount for this board. |
| Eight SG90s | Four hips and four knees | Verify the servo voltage range and centre each servo before fitting its horn. |
| [AA holder](../Assembly/AA-slide/) | Removable power candidate | Check loaded dimensions, polarity, connector ratings and lead clearance. |

## Bench setup

Power the ESP32 from USB. Use a separate current-limited servo supply and a common ground. Keep servo current off the controller pins. Check polarity and voltage at the servo connector before connecting an unloaded servo. Add the second servo only after the first passes. Measure the voltage at the farthest plug and peak current under support.

The optional SZH-EK366 converter takes at least 9 V input and lists 5.2 V output. It is for a compatible external supply. Four AAs are below its input range. Verify the converter output against the actual servo rating.

The cartridge is a mechanical prototype. The full eight-servo supply, controller regulation, fuse, disconnect and cable ratings still require validation. The [original wiring illustration](../Assembly/review/electronics.png) shows approximate routing for the lithium version.
