import csv
from pathlib import Path

base_dir = Path(__file__).parent
input_file = base_dir / "raw_columns.csv"
output_file = base_dir / "valid_columns_report.csv"

raw_columns = [
    {"id": "C-101", "level": "L01", "width_m": "0.4", "depth_m": "0.4", "height_m": "3.5"},
    {"id": "C-102", "level": "L01", "width_m": "0", "depth_m": "0.4", "height_m": "3.5"},
    {"id": "C-103", "level": "L02", "width_m": "0.5", "depth_m": "0.5", "height_m": "4.0"},
    {"id": "C-104", "level": "L02", "width_m": "0.4", "depth_m": "TBD", "height_m": "3.5"},
    {"id": "C-105", "level": "L03", "width_m": "0.6", "depth_m": "0.4", "height_m": "3.0"},
]

input_headers = ["id", "level", "width_m", "depth_m", "height_m"]
output_headers = ["id", "level", "width_m", "depth_m", "height_m", "volume_m3"]

# ۱. ذخیره داده‌های خام در فایل CSV ورودی
with open(input_file, mode="w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=input_headers)
    writer.writeheader()
    writer.writerows(raw_columns)

# ۲. خواندن، اعتبارسنجی و محاسبه حجم بتن
valid_columns = []
total_volume = 0.0

with open(input_file, mode="r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        col_id = row.get("id", "UNKNOWN")
        try:
            width_m = float(row["width_m"])
            depth_m = float(row["depth_m"])
            height_m = float(row["height_m"])

            if width_m <= 0 or depth_m <= 0 or height_m <= 0:
                raise ValueError("All dimensions must be greater than zero")

        except (KeyError, ValueError) as e:
            print(f"[SKIPPED] {col_id}: {e}")
        else:
            volume_m3 = round(width_m * depth_m * height_m, 2)
            total_volume += volume_m3
            print(f"{col_id} | {row['level']} | Volume: {volume_m3} m3")
            valid_columns.append(
                {
                    "id": col_id,
                    "level": row["level"],
                    "width_m": width_m,
                    "depth_m": depth_m,
                    "height_m": height_m,
                    "volume_m3": volume_m3,
                }
            )

# ۳. نوشتن گزارش ستون‌های سالم در فایل CSV جدید
if valid_columns:
    try:
        with open(output_file, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=output_headers)
            writer.writeheader()
            writer.writerows(valid_columns)
        print(f"\nReport saved: {output_file.name}")
    except PermissionError:
        print(f"\n[ERROR] Close '{output_file.name}' in Excel and try again!")

print(f"Valid Columns: {len(valid_columns)} | Total Concrete Volume: {round(total_volume, 2)} m3")