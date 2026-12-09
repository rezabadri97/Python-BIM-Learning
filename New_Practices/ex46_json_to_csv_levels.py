import csv
import json
from pathlib import Path

base_dir = Path(__file__).parent
json_file = base_dir / "bim_config.json"
csv_file = base_dir / "project_levels.csv"

try:
    with open(json_file, "r", encoding="utf-8") as file:
        config = json.load(file)
except (FileNotFoundError, json.JSONDecodeError) as e:
    print(f"[ERROR] {e}")
else:
    rows = []
    for index, level in enumerate(config["allowed_levels"], start=1):
        rows.append({"index": index, "level": level, "project": config["project_name"]})

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["index", "level", "project"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exported {len(rows)} levels to {csv_file.name}")