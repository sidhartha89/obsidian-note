import json
from pathlib import Path

# The vault root is two levels above this file (X/Shell Commands/).
VAULT_PATH = Path(__file__).resolve().parents[2]
APPEARANCE_PATH = VAULT_PATH / ".obsidian" / "appearance.json"
SNIPPET = "ux-customize"

try:
    with open(APPEARANCE_PATH, "r", encoding="utf-8") as f:
        appearance = json.load(f)
except FileNotFoundError:
    print("File not found.")
    raise SystemExit(1)

enabled = appearance.get("enabledCssSnippets", [])

if SNIPPET in enabled:
    enabled.remove(SNIPPET)
    status = "DISABLED ❌"
else:
    enabled.append(SNIPPET)
    status = "ENABLED ✅"

appearance["enabledCssSnippets"] = enabled

with open(APPEARANCE_PATH, "w", encoding="utf-8") as f:
    json.dump(appearance, f, indent=2)
    f.write("\n")

print(f">_ {SNIPPET}.css {status}")
