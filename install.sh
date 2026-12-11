#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed arena-breakout-infinite-overlay-2026
# 2x7f-15fc
