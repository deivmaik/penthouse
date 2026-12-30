#!/bin/zsh
# build, then three small drafts one after another on the GPU
W=${0:A:h:h}; B=/Applications/Blender.app/Contents/MacOS/Blender
$B -b --factory-startup -P "$W/src/model.py" 2>&1 | grep -E "Error|line |OBJECTS|Traceback"
for i in ${=2:-0 1 2}; do $B -b "$W/out/penthouse.blend" -P "$W/src/render.py" -- $i "$W/renders/d$i.png" ${1:-800} 32 ${3:-0.35} 2>&1 | grep -E "Error|Traceback"; done
