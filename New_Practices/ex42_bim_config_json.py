import json
from pathlib import Path

base_dir = Path(__file__).parent
json_file = base_dir / "bim_config.json"

project_config = {
    "project_name": "پروژه برج الف",
    "revit_version": 2025,
    "is_metric": True,
    "allowed_levels": ["L01", "L02", "L03", "Roof"],
    "qa_rules": {
        "min_door_width_m": 0.85,
        "min_fire_rating": 60,
    },
}

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(project_config, file, indent=4 , ensure_ascii=False)

with open(json_file, "r", encoding="utf-8") as file:
    json_data = json.load(file)


min_width = json_data["qa_rules"]["min_door_width_m"]
levels = json_data["allowed_levels"]

print(f"Project: {json_data['project_name']} | Revit: {json_data['revit_version']}")
print(f"Min Door Width: {min_width} m (Type: {type(min_width)})")
print(f"Allowed Levels ({len(levels)}): {', '.join(levels)}")