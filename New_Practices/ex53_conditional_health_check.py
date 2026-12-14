from pathlib import Path
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule
from openpyxl.styles import Font, PatternFill

base_dir = Path(__file__).parent
excel_file = base_dir / "model_health_check.xlsx"

wb = Workbook()
ws = wb.active
ws.title = "Health_Check"

header = ["Level", "Min_Door_Width_m", "Warnings"]
health_data = [
    ["L01", 0.95, 4],
    ["L02", 0.80, 18],
    ["L03", 0.90, 9],
    ["L04", 0.75, 25],
    ["L05", 1.05, 2],
]

ws.append(header)
for row in health_data:
    ws.append(row)

red_color = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
green_color = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")

wrong_cell = CellIsRule(operator="lessThan", formula=["0.9"], fill=red_color)
right_cell = CellIsRule(operator="greaterThanOrEqual", formula=["0.9"], fill=green_color)

ws.conditional_formatting.add("B2:B6", wrong_cell)
ws.conditional_formatting.add("B2:B6", right_cell)

color_scale_rule = ColorScaleRule(
    start_type="min", start_color="63BE7B",
    mid_type="percentile", mid_value=50, mid_color="FFEB84",
    end_type="max", end_color="F8696B",
)
ws.conditional_formatting.add("C2:C6", color_scale_rule)

header_font = Font(bold=True)
for cell in ws[1]:
    cell.font = header_font

for col in ["A", "B", "C"]:
    ws.column_dimensions[col].width = 20

wb.save(excel_file)
print(f"Saved live health check report: {excel_file.name}")