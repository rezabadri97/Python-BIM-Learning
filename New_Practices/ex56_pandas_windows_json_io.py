from pathlib import Path
import pandas as pd

base_dir = Path(__file__).parent
json_file = base_dir / "windows_pandas.json"

windows_data = {
    "Win_ID": ["WIN-01", "WIN-02", "WIN-03", "WIN-04", "WIN-05", "WIN-06"],
    "Level": ["L01", "L01", "L02", "L02", "L03", "L03"],
    "Width_m": [1.5, 2.0, 1.2, 2.5, 2.0, 1.0],
    "Height_m": [1.2, 1.2, 1.25, 1.2, 1.2, 1.2],
    "Glass_Area_m2": [1.8, 2.4, 1.5, 3.0, 2.4, 1.2],
}

# ۱. ساخت دیتافریم و ذخیره در فایل JSON
df = pd.DataFrame(windows_data)
df.to_json(json_file, orient="records", indent=2)

# ۲. خواندن مجدد فایل JSON به داخل یک دیتافریم جدید
loaded_df = pd.read_json(json_file)

# ۳. بازرسی ساختار و آمار جدول
print("--- Shape (Rows, Columns) ---")
print(loaded_df.shape)

print("\n--- First 3 Rows ---")
print(loaded_df.head(3))

print("\n--- Last 2 Rows ---")
print(loaded_df.tail(2))

print("\n--- Info ---")
loaded_df.info()

print("\n--- Describe ---")
print(loaded_df.describe())

print("\n--- Glass_Area_m2 Analysis ---")
glass_areas = loaded_df["Glass_Area_m2"]
print(glass_areas)
print(f"Total Glass Area: {glass_areas.sum()} m2")
print(f"Smallest Glass: {glass_areas.min()} m2")
print(f"Largest Glass: {glass_areas.max()} m2")