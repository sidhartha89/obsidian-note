from pathlib import Path

# The vault root is two levels above this file (X/Shell Commands/).
VAULT_PATH = Path(__file__).resolve().parents[2]
REPO_PATH = str(VAULT_PATH)
data_json_path = str(VAULT_PATH / ".obsidian" / "plugins" / "templater-obsidian" / "data.json")
