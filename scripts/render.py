#!/usr/bin/env python3
"""Live agentic wallpaper: gathers local stats, renders template.html via headless Chrome, sets it as wallpaper."""
import json, os, re, subprocess, glob, time, datetime as dt

HOME = os.path.expanduser("~")
DIR = os.path.dirname(os.path.abspath(__file__))
BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
CHROME = next((b for b in BROWSERS if os.path.exists(b)), None)
if not CHROME:
    raise SystemExit("Needs Google Chrome, Chromium, Brave or Edge in /Applications to render.")

# Folders whose subfolders are git repos. Override with AGENTIC_REPO_DIRS="~/a:~/b".
REPO_DIRS = [os.path.expanduser(p) for p in
             os.environ.get("AGENTIC_REPO_DIRS", "~/Developer:~/code:~/Code:~/Projects:~/dev:~/src:~/repos").split(":")]


def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""


now = dt.datetime.now().astimezone()
today = now.date()

# --- Claude Code activity (prompts per day from session transcripts) ---
days = [today - dt.timedelta(days=i) for i in range(6, -1, -1)]
per_day = {d: 0 for d in days}
sessions_today, projects_today = set(), set()
cutoff = time.time() - 8 * 86400
for f in glob.glob(f"{HOME}/.claude/projects/*/*.jsonl"):
    try:
        if os.path.getmtime(f) < cutoff:
            continue
        with open(f, errors="ignore") as fh:
            for line in fh:
                if '"type":"user"' not in line.replace(" ", ""):
                    continue
                try:
                    o = json.loads(line)
                except Exception:
                    continue
                c = o.get("message", {}).get("content")
                # count only human prompts, not tool results
                if isinstance(c, list) and any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
                    continue
                ts = o.get("timestamp")
                if not ts:
                    continue
                d = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().date()
                if d in per_day:
                    per_day[d] += 1
                if d == today:
                    sessions_today.add(f)
                    projects_today.add(os.path.basename(os.path.dirname(f)))
    except Exception:
        pass

# --- git commits today across ~/Developer ---
repos, commits = [], []
for g in sorted({os.path.realpath(p) for d in REPO_DIRS for p in glob.glob(f"{d}/*/.git")}):
    repo = os.path.dirname(g)
    name = os.path.basename(repo)
    out = sh(f'git -C "{repo}" log --all --since=midnight --format="%ct|%s"')
    lines = [l for l in out.splitlines() if "|" in l]
    if lines:
        repos.append([name, len(lines)])
        for l in lines:
            t, s = l.split("|", 1)
            commits.append((int(t), name, s))
repos.sort(key=lambda r: -r[1])
commits.sort(reverse=True)
commits = [[dt.datetime.fromtimestamp(t).strftime("%H:%M"), n, s[:40]] for t, n, s in commits[:5]]

# --- system ---
batt = sh("pmset -g batt")
m = re.search(r"(\d+)%;\s*(\w+)", batt)
pct = int(m.group(1)) if m else 0
charging = bool(m and m.group(2) in ("charging", "charged")) or "AC Power" in batt
load = float((sh("sysctl -n vm.loadavg").strip("{} ").split() or ["0"])[0])
ncpu = int(sh("sysctl -n hw.ncpu") or 8)
boot = int(re.search(r"sec = (\d+)", sh("sysctl -n kern.boottime")).group(1))
up = int(time.time() - boot)
uptime = f"{up // 86400}d {up % 86400 // 3600}h" if up >= 86400 else f"{up // 3600}h {up % 3600 // 60}m"
oll_bin = sh("command -v ollama || ls /usr/local/bin/ollama /opt/homebrew/bin/ollama 2>/dev/null | head -1")
ollama = len(sh(f'"{oll_bin}" list').splitlines()[1:]) if oll_bin else 0

data = {
    "sessions": len(sessions_today), "prompts": per_day[today], "projects": len(projects_today),
    "week": [[d.strftime("%a")[0], per_day[d]] for d in days],
    "repos": repos, "commits": commits,
    "batt": pct, "charging": charging, "load": load, "ncpu": ncpu, "uptime": uptime, "ollama": ollama,
    "updated": now.strftime("%-I:%M %p"),
}

tpl = open(os.path.join(DIR, "template.html")).read()
html = re.sub(r"/\*DATA\*/.*?/\*END\*/", lambda _: json.dumps(data), tpl, flags=re.S)
page = os.path.join(DIR, "_render.html")
open(page, "w").write(html)

# macOS caches wallpapers by path, so alternate file names
out = os.path.join(DIR, f"wall-{int(time.time())}.png")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=1512,982", "--virtual-time-budget=1500", f"--user-data-dir={DIR}/.chrome",
                f"--screenshot={out}", f"file://{page}"], capture_output=True, timeout=60)
if not os.path.exists(out):
    raise SystemExit("render failed")

jxa = f'''ObjC.import("AppKit");const ws=$.NSWorkspace.sharedWorkspace;const u=$.NSURL.fileURLWithPath("{out}");
const o=$.NSDictionary.dictionaryWithObjectsForKeys([$.NSNumber.numberWithInt(3)],[$.NSWorkspaceDesktopImageScalingKey]);
const s=$.NSScreen.screens;for(let i=0;i<s.count;i++)ws.setDesktopImageURLForScreenOptionsError(u,s.objectAtIndex(i),o,null);'''
subprocess.run(["osascript", "-l", "JavaScript", "-e", jxa], capture_output=True)

for old in glob.glob(os.path.join(DIR, "wall-*.png")):
    if old != out:
        os.remove(old)
print(out, json.dumps(data))
