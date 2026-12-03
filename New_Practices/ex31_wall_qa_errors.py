# Exercise 31: Wall QA Audit with Error Handling (try / except / raise & @property)


class Wall:
    def __init__(self, wall_id, length_m, height_m):
        self.wall_id = wall_id
        self.length_m = length_m
        self.height_m = height_m

    @property
    def length_m(self):
        return self._length_m

    @length_m.setter
    def length_m(self, new_length):
        length = float(new_length)
        if length <= 0:
            raise ValueError(f"Length must be > 0 (got {length})")
        self._length_m = round(length, 2)

    @property
    def height_m(self):
        return self._height_m

    @height_m.setter
    def height_m(self, new_height):
        height = float(new_height)
        if height <= 0:
            raise ValueError(f"Height must be > 0 (got {height})")
        self._height_m = round(height, 2)

    def calculate_area(self):
        return round(self.length_m * self.height_m, 2)

    def __str__(self):
        return (
            f"Wall {self.wall_id} | {self.length_m}m x {self.height_m}m | "
            f"Area: {self.calculate_area()} m2"
        )


raw_walls = [
    {"id": "W-101", "length": "5.5", "height": "3.0"},
    {"id": "W-102", "length": "-4.0", "height": "3.0"},
    {"id": "W-103", "length": "N/A", "height": "3.0"},
    {"id": "W-104", "height": "3.2"},
    {"id": "W-105", "length": "8.0", "height": "2.8"},
]

valid_walls = []
error_log = []

for row in raw_walls:
    wall_id = row.get("id", "UNKNOWN")
    try:
        new_wall = Wall(wall_id, row["length"], row["height"])
    except KeyError as e:
        error_log.append(f"[FAILED] {wall_id}: Missing required key {e}")
    except ValueError as e:
        error_log.append(f"[FAILED] {wall_id}: {e}")
    else:
        valid_walls.append(new_wall)

total_area = 0.0

print("--- VALID WALLS ---")
for rank, wall in enumerate(valid_walls, start=1):
    print(f"[{rank}] {wall}")
    total_area += wall.calculate_area()

print("\n--- QA ERROR LOG ---")
for error in error_log:
    print(error)

print(
    f"\nSummary -> Valid: {len(valid_walls)} | Failed: {len(error_log)} | "
    f"Total Valid Area: {round(total_area, 2)} m2"
)