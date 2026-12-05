import csv
from pathlib import Path

# ۱. تعریف مسیر پوشه و فایل‌ها
base_dir = Path(__file__).parent
schedules_dir = base_dir / "BIM_Project_A" / "Schedules"
schedules_dir.mkdir(parents=True, exist_ok=True)

input_file = schedules_dir / "raw_doors.csv"
output_file = schedules_dir / "clean_doors_report.csv"

valid_doors = []
total_rows = 0

# ۲. خواندن فایل CSV ورودی و اعتبارسنجی ردیف‌ها
try:
    with open(input_file, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total_rows += 1
            door_id = row.get("door_id", "UNKNOWN")

            try:
                width = float(row["width_m"])
                height = float(row["height_m"])
                fire_rating = int(row["fire_rating"])

                if width <= 0 or height <= 0:
                    raise ValueError("Dimensions must be greater than 0")
                if fire_rating < 0:
                    raise ValueError("Fire rating cannot be negative")

            except (ValueError, KeyError) as e:
                print(f"[SKIPPED] {door_id}: {e}")
            else:
                area = round(width * height, 2)
                valid_doors.append(
                    {
                        "door_id": door_id,
                        "family_name": row["family_name"],
                        "level": row["level"],
                        "width_m": width,
                        "height_m": height,
                        "area_m2": area,
                        "fire_rating": fire_rating,
                    }
                )

except FileNotFoundError:
    print(f"[ERROR] Input file not found: {input_file}")

# ۳. مرتب‌سازی از بزرگ‌ترین مساحت به کوچک‌ترین
sorted_doors = sorted(
    valid_doors,
    key=lambda door: door["area_m2"],
    reverse=True,
)

# ۴. نوشتن گزارش تمیز در فایل CSV خروجی
if sorted_doors:
    headers = [
        "door_id",
        "family_name",
        "level",
        "width_m",
        "height_m",
        "area_m2",
        "fire_rating",
    ]
    try:
        with open(output_file, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(sorted_doors)
        print(f"\nReport saved successfully: {output_file.name}")
    except PermissionError:
        print(f"[ERROR] Close '{output_file.name}' in Excel and try again!")

# ۵. چاپ خلاصه آمار در ترمینال
skipped_rows = total_rows - len(sorted_doors)
total_area = round(sum(door["area_m2"] for door in sorted_doors), 2)

print("\n--- SUMMARY ---")
print(f"Total Rows Read : {total_rows}")
print(f"Valid Doors     : {len(sorted_doors)}")
print(f"Skipped Rows    : {skipped_rows}")
print(f"Total Valid Area: {total_area} m2")