#!/bin/zsh
W=${0:A:h:h}; for i in 0 1 2; do /Applications/Blender.app/Contents/MacOS/Blender -b "$W/out/penthouse.blend" -P "$W/src/render.py" -- $i "$W/renders/final$i.png" 2400 ${N:-280} 0.38 2>&1 | grep -E "Error|Traceback|Saved"; done
