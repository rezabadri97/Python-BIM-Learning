# Exercise 27: Concrete Volume & Cost Takeoff (Inheritance, Polymorphism & Default Parameter)


class BimElement:
    def __init__(self, element_id, level):
        self.element_id = element_id
        self.level = level

    def calculate_volume(self):
        return 0.0

    def get_info(self):
        return f"{self.element_id} | Level: {self.level}"


class Beam(BimElement):
    def __init__(self, element_id, level, length, width, height):
        super().__init__(element_id, level)
        self.length = length
        self.width = width
        self.height = height

    def calculate_volume(self):
        return round(self.length * self.width * self.height, 2)

    def __str__(self):
        return f"[Beam] {self.get_info()} | Volume: {self.calculate_volume()} m3"


class Slab(BimElement):
    def __init__(self, element_id, level, area, thickness):
        super().__init__(element_id, level)
        self.area = area
        self.thickness = thickness

    def calculate_volume(self):
        return round(self.area * self.thickness, 2)

    def __str__(self):
        return f"[Slab] {self.get_info()} | Volume: {self.calculate_volume()} m3"


def calculate_cost(items, unit_price=150.0):
    total_volume = 0.0
    for item in items:
        total_volume += item.calculate_volume()
    total_volume = round(total_volume, 2)
    total_cost = round(total_volume * unit_price, 2)
    return total_volume, total_cost


beam_01 = Beam("B-101", "L01", 6.0, 0.4, 0.5)
slab_01 = Slab("S-101", "L01", 80.0, 0.2)
beam_02 = Beam("B-201", "L02", 4.5, 0.4, 0.5)
slab_02 = Slab("S-201", "L02", 65.0, 0.25)

items = [beam_01, slab_01, beam_02, slab_02]

total_vol, total_price = calculate_cost(items)

print("--- CONCRETE TAKEOFF REPORT ---")
for rank, item in enumerate(items, start=1):
    print(f"[{rank}] {item}")

print(f"\nTotal Concrete Volume: {total_vol} m3")
print(f"Estimated Total Cost: ${total_price}")