#!/bin/bash
# Installs the live agentic wallpaper into ~/.agentic-wallpaper, renders it now,
# then refreshes it every 5 minutes via a LaunchAgent.
#   install.sh            install / update (keeps your customised template.html)
#   install.sh --reset    also overwrite template.html with the bundled design
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${AGENTIC_WALLPAPER_HOME:-$HOME/.agentic-wallpaper}"
LABEL="com.agentic.wallpaper"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

mkdir -p "$DEST"
cp "$SRC/render.py" "$DEST/render.py"
if [[ ! -f "$DEST/template.html" || "${1:-}" == "--reset" ]]; then
  cp "$SRC/template.html" "$DEST/template.html"
else
  echo "Kept your existing $DEST/template.html (use --reset to replace it)."
fi

echo "Rendering once to check everything works..."
/usr/bin/python3 "$DEST/render.py" >/dev/null

mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/usr/bin/python3</string><string>$DEST/render.py</string></array>
  <key>StartInterval</key><integer>300</integer>
  <key>RunAtLoad</key><true/>
  <key>LowPriorityIO</key><true/>
  <key>Nice</key><integer>10</integer>
  <key>StandardErrorPath</key><string>$DEST/error.log</string>
</dict></plist>
EOF
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Installed to $DEST. Wallpaper is set and refreshes every 5 minutes."
