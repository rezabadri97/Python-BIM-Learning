from pathlib import Path
import pandas as pd

base_dir = Path(__file__).parent
excel_file = base_dir / "walls_pandas.xlsx"

walls_data = {
    "Wall_ID": ["W-01", "W-02", "W-03", "W-04", "W-05"],
    "Level": ["L01", "L01", "L02", "L02", "L03"],
    "Length_m": [12.5, 8.0, 15.5, 6.0, 10.0],
    "Height_m": [3.2, 3.2, 3.5, 3.5, 3.0],
}

# ۱. ساخت دیتافریم و ذخیره آن در فایل اکسل بدون ستون ایندکس
df = pd.DataFrame(walls_data)
df.to_excel(excel_file, sheet_name="Walls", index=False)

# ۲. خواندن مجدد فایل اکسل به داخل یک دیتافریم جدید
loaded_df = pd.read_excel(excel_file, sheet_name="Walls")

# ۳. بازرسی ساختار و آمار جدول
print("--- Shape (Rows, Columns) ---")
print(loaded_df.shape)

print("\n--- First 3 Rows ---")
print(loaded_df.head(3))

print("\n--- Info ---")
loaded_df.info()

print("\n--- Describe ---")
print(loaded_df.describe())

print("\n--- Length_m Series & Total ---")
lengths = loaded_df["Length_m"]
print(lengths)
print(f"Total Length: {lengths.sum()} m")