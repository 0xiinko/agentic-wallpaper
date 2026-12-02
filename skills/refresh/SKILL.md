---
name: refresh
description: Redraw the agentic wallpaper now, for example after editing ~/.agentic-wallpaper/template.html. Use when the user asks to refresh, redraw or preview the agentic wallpaper.
---

Run:

```bash
/usr/bin/python3 ~/.agentic-wallpaper/render.py
```

If `~/.agentic-wallpaper/render.py` doesn't exist, it isn't installed yet: suggest `/agentic-wallpaper:install`.

The script prints the new image's path and the stats it gathered. Read the image to check it looks right, then summarise the numbers in a line or two.
