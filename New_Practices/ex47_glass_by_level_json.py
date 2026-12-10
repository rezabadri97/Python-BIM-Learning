import csv
import json
from pathlib import Path

base_dir = Path(__file__).parent
csv_file = base_dir / "windows_schedule.csv"
json_file = base_dir / "glass_by_level.json"

glass_by_level = {}
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            w, h = float(row["width_m"]), float(row["height_m"])
        except ValueError:
            continue
        if w > 0 and h > 0:
            level = row["level"]
            glass_by_level[level] = round(glass_by_level.get(level, 0) + (w * h), 2)

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(glass_by_level, file, indent=4)
print(f"Saved {json_file.name}: {glass_by_level}")