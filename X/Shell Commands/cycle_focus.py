import os
import re

# =============================================================
#  CONFIGURATION
# =============================================================
# The vault root is two levels above this script (X/Shell Commands/).
VAULT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSS_PATH = os.path.join(VAULT_ROOT, ".obsidian", "snippets", "ux-focus.css")

MODES = ["ALL", "G1", "G2", "G3", "ZALL"]

# Visual output for the status bar
# ● = visible   ○ = hidden
LABELS = {
    "ALL":  "●●●●",
    "G1":   "●○○○",
    "G2":   "○●○○",
    "G3":   "○○●○",
    "ZALL": "○○○○",
}

# Top-level folders hidden in each mode. "+" and "X" always stay visible.
HIDE = {
    "ALL":  [],
    "G1":   ["Daily Notes", "Index & Bases", "Knowlegde", "Memos", "TaskNotes"],
    "G2":   ["Daily Notes", "Memos", "TaskNotes", "Write"],
    "G3":   ["Index & Bases", "Knowlegde", "Write"],
    "ZALL": ["Daily Notes", "Index & Bases", "Knowlegde", "Memos", "TaskNotes", "Write"],
}

# =============================================================
if not os.path.exists(CSS_PATH):
    print(f"file not found:\n  {CSS_PATH}")
    exit(1)

content = open(CSS_PATH, encoding="utf-8").read()

m = re.search(r"/\* FOCUS-MODE: (\w+) \*/", content)
current = m.group(1) if (m and m.group(1) in MODES) else "ALL"
next_mode = MODES[(MODES.index(current) + 1) % len(MODES)]


# --- main FOCUS-HIDE block (folders hidden per mode) ---
def make_hide_block(mode):
    paths = HIDE[mode]
    if not paths:
        return "/* FOCUS-HIDE: none *//* FOCUS-HIDE-END */"
    sel = ",\n".join(f'div[data-path="{p}"]' for p in paths)
    return f"/* FOCUS-HIDE: {mode} */\n{sel} {{ display: none !important; }}\n/* FOCUS-HIDE-END */"


content = re.sub(r"/\* FOCUS-MODE: \w+ \*/", f"/* FOCUS-MODE: {next_mode} */", content)
content = re.sub(
    r"/\* FOCUS-HIDE:.*?FOCUS-HIDE-END \*/",
    make_hide_block(next_mode),
    content,
    flags=re.DOTALL,
)

open(CSS_PATH, "w", encoding="utf-8").write(content)
print(LABELS[next_mode])
