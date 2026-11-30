# Drill 04 (ex24): Lightweight Composition, Class Attribute (Edit Type) & List Comprehension


class SteelBeam:
    steel_grade = "S275"

    def __init__(self, mark, length_m, weight_per_m):
        self.mark = mark
        self.length_m = length_m
        self.weight_per_m = weight_per_m

    def calculate_weight(self):
        return round(self.length_m * self.weight_per_m, 2)

    def __str__(self):
        return (
            f"Beam {self.mark} | Length: {self.length_m} m | "
            f"Weight: {self.calculate_weight()} kg | Grade: {self.steel_grade}"
        )


class StructuralLevel:
    def __init__(self, level_name):
        self.level_name = level_name
        self.beams = []

    def add_beam(self, beam):
        self.beams.append(beam)

    def get_total_weight(self):
        total_weight = 0.0
        for beam in self.beams:
            total_weight += beam.calculate_weight()
        return round(total_weight, 2)

    def get_heavy_beams(self, min_weight=250.0):
        return [beam for beam in self.beams if beam.calculate_weight() >= min_weight]


# Create level and beam objects
level_02 = StructuralLevel("L02")

beam_1 = SteelBeam("B-101", 6.0, 42.5)
beam_2 = SteelBeam("B-102", 4.5, 30.0)
beam_3 = SteelBeam("B-103", 8.0, 55.0)
beam_4 = SteelBeam("B-104", 5.0, 42.5)

level_02.add_beam(beam_1)
level_02.add_beam(beam_2)
level_02.add_beam(beam_3)
level_02.add_beam(beam_4)

# Initial report
print(f"--- ALL BEAMS ON {level_02.level_name} (INITIAL GRADE: {SteelBeam.steel_grade}) ---")
for beam in level_02.beams:
    print(beam)
print(f"Total Level Steel Weight: {level_02.get_total_weight()} kg")

# Simulate Revit "Edit Type" on steel grade
SteelBeam.steel_grade = "S355"
heavy_beams = level_02.get_heavy_beams(250.0)

print("\n--- HEAVY BEAMS (>= 250.0 kg) AFTER EDIT TYPE ---")
for rank, beam in enumerate(heavy_beams, start=1):
    print(f"[{rank}] {beam}")
print(f"Heavy Beams Count: {len(heavy_beams)}")