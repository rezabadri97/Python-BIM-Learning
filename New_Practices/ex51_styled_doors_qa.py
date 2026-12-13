from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

base_dir = Path(__file__).parent
excel_file = base_dir / "doors_qa_styled.xlsx"

wb = Workbook()
ws = wb.active
ws.title = "Door_QA"

ws.append(["Door_ID", "Level", "Width_m", "Status"])

doors_data = [
    ["D-101", "L01", 0.95],
    ["D-102", "L01", 0.75],
    ["D-103", "L02", 1.10],
    ["D-104", "L02", 0.80],
]

for door in doors_data:
    if door[2] < 0.9:
        status = "FAIL"
    else:
        status = "PASS"
    ws.append([door[0], door[1], door[2], status])

# استایل هدر (سطر ۱)
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")

for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill

# رنگ‌بندی ستون وضعیت (ستون D)
fail_color = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
pass_color = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")

for cell in ws["D"]:
    if cell.value == "PASS":
        cell.fill = pass_color
    elif cell.value == "FAIL":
        cell.fill = fail_color

# تنظیم عرض ستون‌ها و ذخیره نهایی
for col in ["A", "B", "C", "D"]:
    ws.column_dimensions[col].width = 15

wb.save(excel_file)
print(f"Saved styled report: {excel_file.name}")