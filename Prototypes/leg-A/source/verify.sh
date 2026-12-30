#!/bin/sh
set -eu
cd "$(dirname "$0")/../../.."
.venv/bin/python Prototypes/leg-A/source/build.py
.venv/bin/python Prototypes/leg-A/source/check.py
.venv/bin/python Prototypes/leg-A/source/assembly_check.py
node Prototypes/leg-A/source/bundle.cjs
if [ -n "${CHROME:-}" ]; then node Prototypes/leg-A/source/test.cjs; fi
