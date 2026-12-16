from pathlib import Path
import pandas as pd

base_dir = Path(__file__).parent
csv_file = base_dir / "rooms_pandas.csv"

rooms_data = {
    "Room_ID": ["R-101", "R-102", "R-103", "R-104", "R-105", "R-106"],
    "Name": ["Lobby", "Office_A", "Meeting", "Office_B", "Storage", "Archive"],
    "Level": ["L01", "L01", "L01", "L02", "L02", "L02"],
    "Area_m2": [48.0, 24.5, 36.0, 28.0, 12.5, 16.0],
    "Occupancy": [20, 4, 12, 5, 1, 2],
}

# ۱. ساخت دیتافریم و ذخیره آن در فایل CSV بدون ستون ایندکس
df = pd.DataFrame(rooms_data)
df.to_csv(csv_file, index=False)

# ۲. خواندن مجدد فایل CSV به داخل یک دیتافریم جدید
loaded_df = pd.read_csv(csv_file)

# ۳. بازرسی ساختار و آمار جدول
print("--- Shape (Rows, Columns) ---")
print(loaded_df.shape)

print("\n--- First 2 Rows ---")
print(loaded_df.head(2))

print("\n--- Last 2 Rows ---")
print(loaded_df.tail(2))

print("\n--- Info ---")
loaded_df.info()

print("\n--- Describe ---")
print(loaded_df.describe())

print("\n--- Area_m2 Analysis ---")
areas = loaded_df["Area_m2"]
print(areas)
print(f"Total Area: {areas.sum()} m2")
print(f"Average Area: {areas.mean()} m2")