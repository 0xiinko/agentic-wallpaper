#!/bin/bash
# Stops the refresh job and removes it. Your wallpaper stays as-is until you pick a new one.
LABEL="com.agentic.wallpaper"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
rm -f "$HOME/Library/LaunchAgents/$LABEL.plist"
echo "Refresh job removed. Pick a new wallpaper in System Settings > Wallpaper."
