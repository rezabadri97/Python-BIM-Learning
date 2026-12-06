import json
from pathlib import Path

base_dir = Path(__file__).parent
broken_file = base_dir / "broken_config.json"
config_file = base_dir / "bim_config.json"

# ۱. ساخت عمدی فایل JSON خراب به شکل متن ساده (دارای کامای اضافه در انتها)
broken_text = '{"project_name": "Tower_B", "revit_version": 2025,}'
with open(broken_file, mode="w", encoding="utf-8") as file:
    file.write(broken_text)

# ۲. تست مدیریت خطا روی فایل JSON خراب
try:
    with open(broken_file, mode="r", encoding="utf-8") as file:
        json.load(file)
except FileNotFoundError:
    print(f"[ERROR] File not found: {broken_file.name}")
except json.JSONDecodeError as e:
    print(f"[ERROR] Invalid JSON format in {broken_file.name}: {e}")

# ۳. خواندن، آپدیت کردن و ذخیره مجدد فایل bim_config.json
try:
    with open(config_file, mode="r", encoding="utf-8") as file:
        config_data = json.load(file)
except FileNotFoundError:
    print(f"[ERROR] File not found: {config_file.name}")
except json.JSONDecodeError as e:
    print(f"[ERROR] Invalid JSON format in {config_file.name}: {e}")
else:
    # افزودن لول جدید فقط در صورتی که از قبل وجود نداشته باشد
    if "L04" not in config_data["allowed_levels"]:
        config_data["allowed_levels"].append("L04")

    # ویرایش مقدار تودرتو
    config_data["qa_rules"]["min_door_width_m"] = 0.9

    # افزودن کلید جدید در سطح اصلی
    config_data["last_updated_by"] = "BIM_Coordinator"

    # ذخیره مجدد کل دیکشنری آپدیت‌شده با mode="w"
    with open(config_file, mode="w", encoding="utf-8") as file:
        json.dump(config_data, file, indent=4, ensure_ascii=False)

    levels = config_data["allowed_levels"]
    min_width = config_data["qa_rules"]["min_door_width_m"]

    print("Config updated successfully!")
    print(f"Updated Levels ({len(levels)}): {', '.join(levels)}")
    print(f"Updated Min Door Width: {min_width} m")