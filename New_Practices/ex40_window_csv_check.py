import csv
from pathlib import Path

base_dir = Path(__file__).parent
csv_file = base_dir / "windows_schedule.csv"

raw_windows = [
    {"id": "W-101", "level": "L01", "width_m": "1.5", "height_m": "1.2"},
    {"id": "W-102", "level": "L01", "width_m": "N/A", "height_m": "1.2"},
    {"id": "W-103", "level": "L02", "width_m": "2.0", "height_m": "1.5"},
    {"id": "W-104", "level": "L02", "width_m": "1.2", "height_m": "-0.8"},
    {"id": "W-105", "level": "L03", "width_m": "1.8", "height_m": "1.5"},
]

headers = ["id", "level", "width_m", "height_m"]
total_area = 0
valid_windows = []

with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()
    writer.writerows(raw_windows)

with open(csv_file, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        window_id = row.get("id", "UNKNOWN")
        try:
            width_m = float(row["width_m"])
            height_m = float(row["height_m"])
            if width_m <= 0 or height_m <= 0:
                raise ValueError("Dimensions must be greater than zero")
        except (KeyError, ValueError) as e:
            print(f"[SKIPPED] {window_id}: {e}")
        else:
            area = round(width_m * height_m, 2)
            total_area += area
            print(f"{window_id} | {row['level']} | Area: {area} m2")
            valid_windows.append(
                {
                    "id": window_id,
                    "level": row["level"],
                    "width_m": width_m,
                    "height_m": height_m,
                    "area_m2": area,
                }
            )

print(f"\nValid Windows: {len(valid_windows)} | Total Glass Area: {round(total_area, 2)} m2")