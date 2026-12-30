# First motion test · V1

The first question is whether a foot clears the floor after allowing for joint play and printed-part flex. The modeled lift is only about 4 mm. Measure the motion with a ruler behind the toe and a side-on video before attempting a walk.

## Suspended front-right leg

Use the [first-leg guide](FIRST-LEG.md) for fit and the [hardware notes](../../BOM.md) for power constraints. These are geometric angles. Each servo needs its own calibrated centre, direction and limits before translating angles to commands. The table uses positive knee bend, which corresponds to a negative rotation in the CAD. It assumes a fixed hip, with forward and upward positive and the neutral toe centre as the origin.

| Pose | Hip | Knee bend | Forward (mm) | Up (mm) |
|---|---:|---:|---:|---:|
| Neutral | 22° | 44° | 0.00 | 0.00 |
| Back | 18° | 44° | −5.69 | 0.30 |
| Lift | 24° | 56° | −5.79 | 4.21 |
| Swing | 32° | 56° | 5.05 | 3.95 |
| Plant | 26° | 44° | 5.70 | 0.09 |

From the repository root run `python V1/CAD/source/check_stride.py` in the [CAD environment](../CAD/). This compares the 42 mm thigh and 46 mm shin equations with the CAD transformation at five poses. Back to plant spans 11.39 mm relative to the hip. Ground travel, continuous clearance and loaded lift remain untested. The swing reaches the edge of the sampled CAD range. Check cable slack and start with smaller excursions.

## Calibration and stability

Calibrate each servo before fitting its horn. Record offsets for all eight SG90s and check the direction of each mirrored leg. The rear geometry reverses fore-aft travel for the same local angles.

Verify the DevKitC variant and GPIO map before assigning eight PWM outputs. Use a separate regulated servo supply.

V1 has no lateral hip joint. With a symmetric rectangular stance and a centred mass, lifting a corner puts the projected centre of mass on the diagonal edge of the three-foot support triangle. There is zero static margin in this point-contact model. With a catch support, try shifting the body toward the rear before unloading a front foot and toward the front before unloading a rear foot. Check the actual balance point with the battery fitted before attempting free walking.
