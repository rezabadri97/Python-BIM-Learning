from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, Side

base_dir = Path(__file__).parent
excel_file = base_dir / "columns_formatted.xlsx"

wb = Workbook()
ws = wb.create_sheet(title="Columns")
wb.remove(wb["Sheet"])

header = ["Col_ID", "Family_Type", "Level", "Height_m"]
columns_data = [
    ["C-01", "Concrete-Rectangular-Column: 400x400mm", "L01", 3.4],
    ["C-02", "Concrete-Rectangular-Column: 500x500mm", "L01", 3.4],
    ["C-03", "Steel-Wide-Flange-Column: HEB300", "L02", 4.2],
]

ws.append(header)
for row in columns_data:
    ws.append(row)

thin_line = Side(style="thin", color="000000")
border_line = Border(left=thin_line, right=thin_line, top=thin_line, bottom=thin_line)
center_align = Alignment(horizontal="center", vertical="center")
header_font = Font(bold=True)

for row in ws.iter_rows():
    for cell in row:
        cell.border = border_line
        cell.alignment = center_align

for cell in ws[1]:
    cell.font = header_font

for col in ws.iter_cols():
    max_length = 0
    col_letter = col[0].column_letter
    for cell in col:
        text = str(cell.value or "")
        if len(text) > max_length:
            max_length = len(text)
    ws.column_dimensions[col_letter].width = max_length + 4

wb.save(excel_file)
print(f"Saved {excel_file.name} | Sheets: {wb.sheetnames}")