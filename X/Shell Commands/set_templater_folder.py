import json

from config import data_json_path

# Possible template folders.
values = ["X/Template", "X/Template/Snippet"]

try:
    with open(data_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    print("File not found.")
    raise SystemExit(1)

current = data.get("templates_folder", "")

if current in values:
    next_index = (values.index(current) + 1) % len(values)
    data["templates_folder"] = values[next_index]
else:
    print(f"Unexpected value: '{current}'. Setting the first value as default.")
    data["templates_folder"] = values[0]

with open(data_json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print(f">_ {data['templates_folder']} ✅")
