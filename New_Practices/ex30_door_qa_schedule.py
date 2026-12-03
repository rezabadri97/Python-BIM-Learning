# Exercise 30: Fire-Rated Door Schedule QA (Composition, @property, @classmethod & Sorting)


class Door:
    def __init__(self, door_id, level, width_m, fire_rating):
        self.door_id = door_id
        self.level = level
        self._width_m = width_m
        self.fire_rating = fire_rating

    @property
    def width_m(self):
        return self._width_m

    @width_m.setter
    def width_m(self, new_width):
        if new_width <= 0:
            print(
                f"[WARNING] Door {self.door_id}: "
                f"Width must be > 0. Update rejected ({new_width} m)."
            )
        else:
            self._width_m = new_width

    @staticmethod
    def millimeters_to_meters(mm_value):
        return round(mm_value / 1000, 2)

    @classmethod
    def from_millimeters(cls, door_id, level, width_mm, fire_rating):
        width_m = cls.millimeters_to_meters(width_mm)
        return cls(door_id, level, width_m, fire_rating)

    def __str__(self):
        return (
            f"Door {self.door_id} | Level: {self.level} | "
            f"Width: {self.width_m} m | Fire Rating: {self.fire_rating} min"
        )


class DoorSchedule:
    def __init__(self, project_name):
        self.project_name = project_name
        self.doors = []

    def add_door(self, door):
        self.doors.append(door)

    def get_fire_rated_doors(self, min_rating=60):
        return [door for door in self.doors if door.fire_rating >= min_rating]


schedule_01 = DoorSchedule("Tower_A")

door_01 = Door("D-101", "L01", 0.9, 60)
door_02 = Door("D-102", "L01", 1.2, 90)
door_03 = Door.from_millimeters("D-201", "L02", 850, 0)
door_04 = Door.from_millimeters("D-202", "L02", 1050, 60)

for door in [door_01, door_02, door_03, door_04]:
    schedule_01.add_door(door)

# Test property guard
door_01.width_m = -0.8

# Filter and sort from widest to narrowest
fire_doors = schedule_01.get_fire_rated_doors()
sorted_fire_doors = sorted(fire_doors, key=lambda d: d.width_m, reverse=True)

print(f"\n--- FIRE-RATED DOOR SCHEDULE: {schedule_01.project_name} (Min 60 min) ---")
for rank, door in enumerate(sorted_fire_doors, start=1):
    print(f"[{rank}] {door}")

print(f"\nFire-Rated Doors Found: {len(sorted_fire_doors)} / {len(schedule_01.doors)}")