---
name: uninstall
description: Turn off the agentic wallpaper's background refresh job. Use when the user asks to uninstall, stop or remove the agentic wallpaper.
disable-model-invocation: true
---

Run:

```bash
bash "${CLAUDE_PLUGIN_ROOT}/scripts/uninstall.sh"
```

Then tell the user:
- the refresh job is removed, and the wallpaper stays as it is until they choose another in System Settings > Wallpaper
- their files in `~/.agentic-wallpaper` were left in place, and they can delete that folder to remove everything
- to stop the end-of-turn hook too, they can disable or uninstall the plugin with `/plugin`
