# agentic-wallpaper

A Claude Code plugin that gives your Mac a pure-black (OLED-friendly) wallpaper: the pixel Claude Code mascot at the centre of an agent mesh, with live panels that keep themselves up to date.

- **Agent activity:** Claude Code sessions, prompts and projects today, plus a 7-day chart
- **Shipped today:** git commits since midnight in your repos, and a terminal card listing the latest 5
- **Runtime:** battery, CPU load, uptime and local Ollama models

The wallpaper redraws every 5 minutes, and also whenever a Claude Code turn ends (at most once a minute). Everything is read from your own Mac. Nothing is sent anywhere.

## Install

In Claude Code:

```
/plugin marketplace add 0xiinko/agentic-wallpaper
/plugin install agentic-wallpaper@agentic-wallpaper
```

Then run `/reload-plugins` (or start a new session), and:

```
/agentic-wallpaper:install
```

## Commands

| Command | What it does |
| --- | --- |
| `/agentic-wallpaper:install` | Sets the wallpaper and starts the 5-minute refresh. Run it again after a plugin update. |
| `/agentic-wallpaper:refresh` | Redraws the wallpaper now, for example after editing the design |
| `/agentic-wallpaper:uninstall` | Stops the refresh job |

## Needs

- macOS
- Google Chrome, Chromium, Brave or Edge in `/Applications` (used to draw the image, out of sight)
- git and Ollama are optional. Their panels show zeros without them.

## Customise

- **Design:** edit `~/.agentic-wallpaper/template.html`, then run `/agentic-wallpaper:refresh`. Updates keep your edits. `install.sh --reset` restores the bundled design.
- **Repo folders:** it looks for git repos inside `~/Developer`, `~/code`, `~/Projects`, `~/dev`, `~/src` and `~/repos`. To change that, set `AGENTIC_REPO_DIRS` (colon-separated paths) in the `EnvironmentVariables` of `~/Library/LaunchAgents/com.agentic.wallpaper.plist`.

## Without Claude Code

```bash
bash scripts/install.sh     # install
bash scripts/uninstall.sh   # remove
```
