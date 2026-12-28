# Small DIY quadruped

**[Bill of materials](V1/HARDWARE.md)** · 15 printed parts, 8 servos and the hardware for one robot.

**Current work · [V1 land walker](V1/README.md)** — [3D assembly](V1/V1-viewer.html) · [First-leg print guide](V1/FIRST-LEG.md) · [Two-plate print set](P2S-PLA/PRINT.txt)

**Earlier standalone fixture · [Q01 bench leg](leg-A/README.md)** — [Assembly viewer](leg-A/Q01-viewer.html) · [STEP](leg-A/models/Q01-A.step) · [Print the fit gauge first](leg-A/prints/00-fit-gauge.stl)

**First goal** — Stand on a level floor, take ten slow steps and stop upright. Start with two powered joints per leg, eight servos in total. A low, wide stance leaves room for the legs to swing. Plan space for the feet and their motion beyond the body.

## Amphibious roadmap

1. **Walk on land.** Use the SG90 pair for dry bench tests. Plan replaceable servo mounts when designing the chassis. Future servos may require different brackets, horns and power electronics.
2. **Swim on the surface.** Aim to float upright with the motors off, then move forward, turn both ways and stop in calm water. The proposed layout uses two independently controlled thrusters for steering. The legs stay parked. Keep the SG90s dry or replace them before water exposure.
3. **Dive later.** Revisit depth control, sealing, buoyancy and recovery after surface trials. Underwater walking is out of scope.

For the first float test, use an empty sealed hull with secured dummy weights matching the planned components and their positions. Check for leaks, tipping and clearance above the waterline before installing live electronics. The V1 CAD covers the complete land walker. Hull size, battery, thrusters and leg stowage remain open.

## First experiment

1. Start with two positional micro servos and a controller. Print one matching leg at the design scale. Scaling every part down would shrink the mounting holes and servo pockets too.
2. Check the case, mounting tabs, horn, shaft position and cable clearance. Centre the servos before fitting the horns. Use a suitable separate servo supply with a common ground to the controller.
3. Support the body mount and slowly lift, swing and plant the foot. Test under a representative load before duplicating the leg. For example, for a proposed 300 g robot, half its weight on one foot with a 4 cm horizontal lever arm gives about 0.6 kgf·cm at the joint. Actual loads vary with posture and motion. Stall torque is a brief limit, not a working rating.
4. Check for binding, overheating, voltage drops and slipping horns. Once all four legs are installed, shift the weight inside the triangle formed by the three supporting feet before lifting the fourth.
