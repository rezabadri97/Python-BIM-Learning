from pathlib import Path
from openpyxl import Workbook, load_workbook

base_dir = Path(__file__).parent
excel_file = base_dir / "walls_schedule.xlsx"

walls_data = [
    ["W-01", "L01", 12.5],
    ["W-02", "L01", 8.0],
    ["W-03", "L02", 15.5],
]

# ۱. ساخت فایل اکسل، نام‌گذاری شیت و نوشتن هدر و داده‌ها
wb = Workbook()
ws = wb.active
ws.title = "Walls"

ws.append(["Wall_ID", "Level", "Length_m"])
for wall in walls_data:
    ws.append(wall)

# ۲. اضافه کردن ردیف جمع کل با فرمول اکسل و ذخیره نهایی
ws["A5"] = "Total"
ws["C5"] = "=SUM(C2:C4)"
wb.save(excel_file)

# ۳. خواندن مجدد فایل و چاپ داده‌ها
loaded_wb = load_workbook(excel_file)
loaded_ws = loaded_wb["Walls"]

print(f"Sheet: {loaded_ws.title}")
for wall_id, level, length in loaded_ws.iter_rows(min_row=2, max_row=4, values_only=True):
    print(f"{wall_id} | {level} | {length} m")