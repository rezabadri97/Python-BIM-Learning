from pathlib import Path

base_dir = Path(__file__).parent
new_dir = base_dir / "BIM_Project_A" / "QA_Reports"
new_dir.mkdir(parents=True, exist_ok=True)

door_file = new_dir / "doors_report.csv"

print(f"Folder ready: {new_dir}\n")

print("--- TARGET REPORT FILE INFO ---")
print(f"Full Name : {door_file.name}")
print(f"Stem      : {door_file.stem}")
print(f"Suffix    : {door_file.suffix}")
print(f"Exists    : {door_file.exists()}\n")

py_files = list(base_dir.glob("*.py"))
print(f"--- PYTHON SCRIPTS FOUND ({len(py_files)}) ---")
for rank, file in enumerate(py_files, start=1):
    print(f"[{rank}] {file.stem}")