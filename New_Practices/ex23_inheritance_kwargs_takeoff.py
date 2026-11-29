# Drill 03 (ex23): Inheritance, Polymorphism, **kwargs Updater & Tuple Unpacking


class BuildingElement:
    def __init__(self, element_id, level):
        self.element_id = element_id
        self.level = level
        self.params = {}

    def update_params(self, **new_params):
        for key, value in new_params.items():
            self.params[key] = value

    def calculate_area(self):
        return 0.0


class Wall(BuildingElement):
    def __init__(self, element_id, level, length_m, height_m):
        super().__init__(element_id, level)
        self.length_m = length_m
        self.height_m = height_m

    def calculate_area(self):
        return round(self.length_m * self.height_m, 2)

    def __str__(self):
        return (
            f"[Wall] ID: {self.element_id} | Level: {self.level} | "
            f"Area: {self.calculate_area()} m2 | Params: {self.params}"
        )


class Floor(BuildingElement):
    def __init__(self, element_id, level, width_m, depth_m):
        super().__init__(element_id, level)
        self.width_m = width_m
        self.depth_m = depth_m

    def calculate_area(self):
        return round(self.width_m * self.depth_m, 2)

    def __str__(self):
        return (
            f"[Floor] ID: {self.element_id} | Level: {self.level} | "
            f"Area: {self.calculate_area()} m2 | Params: {self.params}"
        )


def calculate_takeoff_totals(elements, unit_cost=120.0):
    total_area = 0.0
    for elem in elements:
        total_area += elem.calculate_area()
    total_area = round(total_area, 2)
    total_cost = round(total_area * unit_cost, 2)
    return total_area, total_cost


wall_1 = Wall(101, "L01", 8.0, 3.0)
floor_1 = Floor(201, "L01", 10.0, 6.0)
wall_2 = Wall(102, "L02", 5.5, 3.0)
floor_2 = Floor(202, "L02", 8.0, 5.0)

model_elements = [wall_1, floor_1, wall_2, floor_2]

print("--- REVIT FINISH TAKEOFF REPORT ---")
for elem in model_elements:
    elem.update_params(phase="Tender", checked=True)
    print(elem)

total_area, total_cost = calculate_takeoff_totals(model_elements)

print("\n--- TAKEOFF SUMMARY ---")
print(f"Total Elements: {len(model_elements)}")
print(f"Total Surface Area: {total_area} m2")
print(f"Estimated Total Cost: ${total_cost}")