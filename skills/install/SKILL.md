---
name: install
description: Install or update the agentic wallpaper on this Mac. It sets the wallpaper and refreshes it every 5 minutes. Use when the user asks to install, set up, update or reset the agentic wallpaper.
disable-model-invocation: true
---

Install the agentic wallpaper.

1. Check this is macOS (`uname` prints `Darwin`). If it isn't, stop and say the plugin only works on macOS.
2. Run:

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}/scripts/install.sh"
   ```

   If the user asked to reset the design, add `--reset`. That replaces their customised `~/.agentic-wallpaper/template.html` with the bundled design, so mention it before running.
3. If the script says no Chromium-based browser was found, tell the user to install Google Chrome, Chromium, Brave or Edge and run `/agentic-wallpaper:install` again.
4. Tell the user what changed, in plain words:
   - the wallpaper is set, and a background job redraws it every 5 minutes
   - it also redraws when a Claude Code turn ends, at most once a minute
   - the files are in `~/.agentic-wallpaper`, and editing `template.html` there changes the design
   - `/agentic-wallpaper:uninstall` turns it off
