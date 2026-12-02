#!/bin/bash
# Claude Code Stop hook: redraw the wallpaper when an agent finishes a turn,
# at most once a minute. Does nothing if the wallpaper job isn't installed.
LABEL="com.agentic.wallpaper"
STAMP="${TMPDIR:-/tmp}/agentic-wallpaper.stamp"
launchctl print "gui/$(id -u)/$LABEL" >/dev/null 2>&1 || exit 0
[[ -n "$(find "$STAMP" -mmin -1 2>/dev/null)" ]] && exit 0
touch "$STAMP"
launchctl kickstart "gui/$(id -u)/$LABEL" >/dev/null 2>&1
exit 0
