from pathlib import Path
from openpyxl import Workbook, load_workbook

base_dir = Path(__file__).parent
excel_file = base_dir / "rooms_report.xlsx"

rooms_data = [
    ["R-101", "Office", 24.5],
    ["R-102", "Meeting", 35.0],
    ["R-103", "Storage", 12.5],
    ["R-104", "Lobby", 48.0],
]

wb = Workbook()
rooms = wb.active
rooms.title = "Rooms"

rooms.append(["Room_ID", "Name", "Area_m2"])
for room in rooms_data:
    rooms.append(room)

summary = wb.create_sheet(title="Summary")
summary.append(["Metric", "Value"])
summary.append(["Total Rooms", len(rooms_data)])
summary.append(["Total Area (m2)", "=SUM(Rooms!C2:C5)"])
summary.append(["Average Area (m2)", "=AVERAGE(Rooms!C2:C5)"])

wb.save(excel_file)

rwb = load_workbook(excel_file, data_only=True)
print(f"Sheets: {rwb.sheetnames}")

sheet_rooms = rwb["Rooms"]
for _, name, area in sheet_rooms.iter_rows(min_row=2, values_only=True):
    print(f"{name}: {area} m2")