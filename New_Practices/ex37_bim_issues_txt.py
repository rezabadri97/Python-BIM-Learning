from pathlib import Path

base_dir = Path(__file__).parent
issues_dir = base_dir / "BIM_Project_A" / "Issues"
issues_dir.mkdir(parents=True, exist_ok=True)

archived_file = issues_dir / "archived_issues.txt"
issues_file = issues_dir / "model_issues.txt"
urgent_file = issues_dir / "urgent_issues.txt"

initial_issues = [
    "HIGH | L01 | Fire door D-104 missing rating",
    "LOW | L01 | Room tag R-102 overlapping wall",
    "   ",
    "HIGH | L02 | Structural beam clashes with HVAC duct",
    "MEDIUM | L02 | Window W-205 sill height mismatch",
]

new_issues = [
    "LOW | L03 | Sheet A-301 titleblock date outdated",
    "HIGH | L03 | Unplaced room found in schedule",
]

# 1. تست ایمنی روی فایل ناموجود
try:
    with open(archived_file, mode="r", encoding="utf-8") as file:
        file.read()
except FileNotFoundError:
    print(f"[WARNING] Archive file not found: {archived_file.name}\n")

# 2. ثبت اولیه (mode="w") و اضافه کردن موارد جدید (mode="a")
with open(issues_file, mode="w", encoding="utf-8") as file:
    for issue in initial_issues:
        file.write(f"{issue}\n")

with open(issues_file, mode="a", encoding="utf-8") as file:
    for issue in new_issues:
        file.write(f"{issue}\n")

# 3. خواندن، پاک‌سازی و حذف خطوط خالی
valid_issues = []
with open(issues_file, mode="r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        if clean_line:
            valid_issues.append(clean_line)

# 4. جداسازی و ذخیره موارد بحرانی
high_issues = []
with open(urgent_file, mode="w", encoding="utf-8") as file:
    for issue in valid_issues:
        if issue.startswith("HIGH"):
            file.write(f"{issue}\n")
            high_issues.append(issue)

# 5. گزارش نهایی در ترمینال
print("--- URGENT (HIGH) BIM ISSUES ---")
for rank, issue in enumerate(high_issues, start=1):
    print(f"[{rank}] {issue}")

print(f"\nTotal Valid Issues : {len(valid_issues)}")
print(f"Urgent (HIGH) Count: {len(high_issues)}")