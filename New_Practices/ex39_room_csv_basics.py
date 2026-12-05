import csv
from pathlib import Path

csv_file = Path(__file__).parent / "rooms_simple.csv"

rooms = [
    {"id": "R-101", "name": "Office", "area_m2": 18.5},
    {"id": "R-102", "name": "Conference", "area_m2": 32.0},
    {"id": "R-103", "name": "Storage", "area_m2": 12.0},
    {"id": "R-104", "name": "Lobby", "area_m2": 45.5},
]

headers = ["id", "name", "area_m2"]

# ۱. نوشتن داده‌ها در فایل CSV
with open(csv_file, mode="w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rooms)

# ۲. خواندن مجدد فایل CSV و فیلتر کردن فضاهای بزرگ‌تر از ۲۰ مترمربع
with open(csv_file, mode="r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        area = float(row["area_m2"])
        if area > 20:
            print(f"{row['id']} | {row['name']} | {area} m2")