#!/bin/sh
# Recreate the working layout the build scripts expect (paths are absolute under /home/claude).
# Run from the repo root: sh build/tools/restore.sh
set -e
R=$(pwd)
mkdir -p /home/claude/deploy /home/claude/ru /home/claude/canvas/project /home/claude/figparse /home/claude/covers
[ "$R" = /home/claude/design_portfolio_v2 ] || ln -sfn "$R" /home/claude/design_portfolio_v2
cp build/*.py build/vals.js /home/claude/deploy/
cp build/ru/* /home/claude/ru/
cp build/canvas/* /home/claude/canvas/project/
cp build/tools/blobmap.json build/tools/atria_blobs.json build/tools/shotcover_any.py /home/claude/
cp -r build/figparse/* /home/claude/figparse/
cd /home/claude/figparse && npm install --silent
echo "Restored. A .fig goes to /home/claude/figfile/x/canvas.fig (unzip the .fig: it is a zip with canvas.fig inside), then: cd /home/claude/figparse && node parse.mjs"
