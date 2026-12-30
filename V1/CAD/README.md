# CAD and build scripts

[Current sliding AA assembly](STEP/Quadruped-V1-AA-slide.step) · [Front-right leg](STEP/FR-leg.step) · [Individual models](STEP/) · [Source](source/)

The AA assembly uses a solid holder envelope. See the [assembly guide](../Assembly/) for the latch animation, test results and limitations. The [original model](STEP/Quadruped-V1.step) uses tray 11. [Earlier AA model](STEP/Quadruped-V1-AA.step) uses parts 13 and 14.

## Rebuild

Run from the repository root with Python 3.12, Node.js and npm. Viewer builds use the shared local dependencies in .render. The slicer scripts require the macOS Bambu Studio installation and the P2S presets.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r V1/CAD/source/requirements.txt
mkdir -p .render
cp V1/CAD/source/package.json .render/
npm install --prefix .render
.venv/bin/python V1/CAD/source/robot.py
.venv/bin/python V1/CAD/source/check.py
.venv/bin/python V1/CAD/source/stages.py
.venv/bin/python V1/CAD/source/timeline.py
node V1/CAD/source/bundle.cjs
.venv/bin/python V1/CAD/source/aa_slide.py
node V1/CAD/source/aa_slide_view.cjs
.venv/bin/python V1/CAD/source/full_aa.py
.venv/bin/python V1/CAD/source/aa_slide_slice.py
```

For a smoke test of the original viewer, set CHROME to the local Chromium executable and run `node V1/CAD/source/test.cjs`. Run `.venv/bin/python V1/CAD/source/check_stride.py` to compare the five test poses with CAD.

Run the [screw-on case scripts](../Assembly/AA/) only to regenerate that alternative. The original tray jobs are rebuilt with `wide.py` for the complete set or `slice.py` followed by `preflight.py` for individual and grouped alternatives.
