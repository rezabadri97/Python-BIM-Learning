# Exercise 28: Room Area Audit (@property Guard, **kwargs & Sorting)


class Room:
    def __init__(self, room_id, name, area_m2):
        self.room_id = room_id
        self.name = name
        self._area_m2 = area_m2
        self.params = {}

    @property
    def area_m2(self):
        return self._area_m2

    @area_m2.setter
    def area_m2(self, new_area):
        if new_area <= 0:
            print(
                f"[WARNING] Room {self.room_id}: "
                f"Area must be > 0. Update rejected ({new_area} m2)."
            )
        else:
            self._area_m2 = new_area

    def add_parameters(self, **params):
        for key, value in params.items():
            self.params[key] = value

    def __str__(self):
        return (
            f"{self.room_id} - {self.name} | "
            f"Area: {self.area_m2} m2 | Params: {self.params}"
        )


room_01 = Room("R-101", "Reception", 32.5)
room_02 = Room("R-102", "Office A", 18.0)
room_03 = Room("R-103", "Meeting Room", 24.0)

room_01.add_parameters(floor_finish="Marble", department="Public")
room_02.add_parameters(floor_finish="Carpet", occupancy=4)
room_03.add_parameters(acoustic_rating=50)

# Test property guard
room_02.area_m2 = -12.0
room_03.area_m2 = 40.0

rooms = [room_01, room_02, room_03]
sorted_rooms = sorted(rooms, key=lambda room: room.area_m2, reverse=True)

total_area = 0.0

print("\n--- ARCHITECTURAL ROOM AUDIT ---")
for rank, room in enumerate(sorted_rooms, start=1):
    print(f"[{rank}] {room}")
    total_area += room.area_m2

print(f"\nTotal Rooms Area: {round(total_area, 2)} m2")