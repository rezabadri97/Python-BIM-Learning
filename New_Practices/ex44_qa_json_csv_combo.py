import csv
import json
from pathlib import Path

base_dir = Path(__file__).parent
config_file = base_dir / "bim_config.json"
doors_file = base_dir / "doors_qa_input.csv"

# ۱. خواندن قوانین استاندارد از فایل JSON
config = None
try:
    with open(config_file, mode="r", encoding="utf-8") as file:
        config = json.load(file)
except (FileNotFoundError, PermissionError, json.JSONDecodeError) as e:
    print(f"[ERROR] Failed to load config: {e}")

# ۲. ساخت فایل CSV ورودی
raw_doors = [
    {"id": "D-101", "level": "L01", "width_m": "0.95"},
    {"id": "D-102", "level": "L02", "width_m": "0.75"},
    {"id": "D-103", "level": "L99", "width_m": "1.0"},
    {"id": "D-104", "level": "L03", "width_m": "N/A"},
    {"id": "D-105", "level": "L01", "width_m": "1.2"},
]

headers = ["id", "level", "width_m"]
with open(doors_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()
    writer.writerows(raw_doors)

# ۳. ممیزی جدول CSV با قوانین خوانده‌شده از JSON
if config is not None:
    min_door = config["qa_rules"]["min_door_width_m"]
    allowed_levels = config["allowed_levels"]

    passed_doors = []
    failed_doors = []

    try:
        with open(doors_file, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                door_id = row.get("id", "UNKNOWN")
                level = row.get("level", "")

                try:
                    width_m = float(row["width_m"])
                    if width_m <= 0:
                        raise ValueError("Width must be positive")
                except (ValueError, KeyError) as e:
                    failed_doors.append(row)
                    print(f"[FAIL] {door_id} | Invalid width data: {e}")
                    continue

                if level not in allowed_levels:
                    failed_doors.append(row)
                    print(f"[FAIL] {door_id} | Level '{level}' is not in allowed levels")
                elif width_m < min_door:
                    failed_doors.append(row)
                    print(f"[FAIL] {door_id} | Width {width_m} m is below minimum ({min_door} m)")
                else:
                    passed_doors.append(row)
                    print(f"[PASS] {door_id} | {level} | {width_m} m")

        print(f"\nQA Summary -> Passed: {len(passed_doors)} | Failed: {len(failed_doors)}")

    except (FileNotFoundError, PermissionError) as e:
        print(f"[ERROR] Could not read CSV file: {e}")