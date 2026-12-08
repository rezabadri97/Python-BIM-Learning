import csv
import json
from pathlib import Path

base_dir = Path(__file__).parent
csv_file = base_dir / "rooms_simple.csv"
json_file = base_dir / "rooms_summary.json"

areas = []
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        areas.append(float(row["area_m2"]))

summary = {"room_count": len(areas), "total_area_m2": round(sum(areas), 2)}
with open(json_file, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)
print(f"Saved {json_file.name}: {summary}")