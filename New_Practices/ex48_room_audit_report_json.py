import csv
import json
from pathlib import Path

base_dir = Path(__file__).parent
csv_file = base_dir / "rooms_simple.csv"
json_file = base_dir / "room_audit_report.json"

rooms = []
try:
    with open(csv_file, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            rooms.append({"id": row["id"], "name": row["name"], "area_m2": float(row["area_m2"])})
except (FileNotFoundError, ValueError) as e:
    print(f"[ERROR] {e}")
else:
    largest = max(rooms, key=lambda r: r["area_m2"])
    small_ids = [r["id"] for r in rooms if r["area_m2"] < 20]
    avg_area = round(sum(r["area_m2"] for r in rooms) / len(rooms), 2)
    report = {
        "total_rooms": len(rooms),
        "avg_area_m2": avg_area,
        "largest_room": largest,
        "small_room_ids": small_ids,
    }
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
    print(f"Saved {json_file.name} | Largest: {largest['id']} ({largest['area_m2']} m2) | Small: {small_ids}")