# Exercise 32: Space Occupancy Audit (try / except / else / finally & @property)


class Space:
    def __init__(self, space_id, area_m2, occupants):
        self.space_id = space_id
        self.area_m2 = area_m2
        self.occupants = occupants

    @property
    def area_m2(self):
        return self._area_m2

    @area_m2.setter
    def area_m2(self, new_area):
        area = float(new_area)
        if area <= 0:
            raise ValueError(f"Area must be > 0 (got {area})")
        self._area_m2 = round(area, 2)

    @property
    def occupants(self):
        return self._occupants

    @occupants.setter
    def occupants(self, new_occupants):
        count = int(new_occupants)
        if count < 0:
            raise ValueError(f"Occupants must be >= 0 (got {count})")
        self._occupants = count

    def area_per_person(self):
        return round(self.area_m2 / self.occupants, 2)

    def __str__(self):
        return (
            f"Space {self.space_id} | Area: {self.area_m2} m2 | "
            f"Occupants: {self.occupants} | Density: {self.area_per_person()} m2/person"
        )


raw_spaces = [
    {"id": "R-101", "area": "45.0", "occupants": "5"},
    {"id": "R-102", "area": "20.0", "occupants": "0"},
    {"id": "R-103", "area": "-18.0", "occupants": "3"},
    {"id": "R-104", "area": "30.0", "occupants": "N/A"},
    {"id": "R-105", "area": "60.0"},
    {"id": "R-106", "area": "55.0", "occupants": "4"},
]

valid_spaces = []
error_log = []
processed_count = 0

for row in raw_spaces:
    space_id = row.get("id", "UNKNOWN")
    try:
        space = Space(space_id, row["area"], row["occupants"])
        space.area_per_person()
    except KeyError as e:
        error_log.append(f"[FAILED] {space_id}: Missing required key {e}")
    except ValueError as e:
        error_log.append(f"[FAILED] {space_id}: {e}")
    except ZeroDivisionError:
        error_log.append(f"[FAILED] {space_id}: Cannot calculate density with 0 occupants")
    else:
        valid_spaces.append(space)
    finally:
        processed_count += 1

print("--- VALID SPACES ---")
for rank, space in enumerate(valid_spaces, start=1):
    print(f"[{rank}] {space}")

print("\n--- QA ERROR LOG ---")
for error in error_log:
    print(error)

print(
    f"\nSummary -> Processed: {processed_count} | "
    f"Valid: {len(valid_spaces)} | Failed: {len(error_log)}"
)