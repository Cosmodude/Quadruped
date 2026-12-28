#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
.venv/bin/python leg-A/source/build.py
.venv/bin/python leg-A/source/check.py
.venv/bin/python leg-A/source/assembly_check.py
node leg-A/source/bundle.cjs
if [ -n "${CHROME:-}" ]; then node leg-A/source/test.cjs; fi
