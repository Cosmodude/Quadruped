# Quadruped V1

A 3D-printed ESP32 walker with eight SG90 servos and 15 printed parts in the original build. The slide-out AA version uses 16. It measures **152 × 146 × 125 mm** in its neutral stance.

[Bill of materials](V1/HARDWARE.md) · [Parts list (CSV)](V1/BOM.csv) · [Assembly guide](V1/README.md) · [STEP model](V1/models/Quadruped-V1.step) · [P2S print files](P2S-PLA/)

![V1 CAD model showing the four articulated legs and vented top cover](V1/review/overview.png)

## First test

1. [Print one front leg and the fit gauge](V1/FIRST-LEG.md) at 100% scale. Check the servo fit and cable clearance.
2. Centre both servos before fitting the horns. Use a separate servo supply with a shared controller ground.
3. Support the chassis and [test the foot motion](V1/GAIT.md). Check for binding, slipping and overheating under load.

**First goal** — Take ten slow steps on level ground and stop upright. V1 is an untested land prototype. Surface swimming and diving are future goals.

## Design references

- [MiniKame](https://github.com/JavierIH/miniKame) — compact chassis
- [8DOF Quadrabot](https://github.com/gbrickell/8DOF_quadrabot) — eight-servo walking sequence
- [SpotMicroESP32](https://github.com/michaelkubina/SpotMicroESP32) — mechanical assembly and servo calibration
- [Leika](https://github.com/runeharlyk/SpotMicroESP32-Leika) — crawl gait and web controls
