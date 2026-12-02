# Exercise 29: Curtain Wall Panels (@staticmethod, @classmethod & List Comprehension)


class CurtainPanel:
    def __init__(self, element_id, width_m, height_m):
        self.element_id = element_id
        self.width_m = width_m
        self.height_m = height_m

    @staticmethod
    def feet_to_meters(feet_value):
        return round(feet_value * 0.3048, 2)

    @classmethod
    def from_imperial(cls, element_id, width_ft, height_ft):
        width_m = cls.feet_to_meters(width_ft)
        height_m = cls.feet_to_meters(height_ft)
        return cls(element_id, width_m, height_m)

    def calculate_area(self):
        return round(self.width_m * self.height_m, 2)

    def __str__(self):
        return (
            f"Panel {self.element_id} | {self.width_m}m x {self.height_m}m | "
            f"Area: {self.calculate_area()} m2"
        )


panel_01 = CurtainPanel("CP-01", 1.5, 2.8)
panel_02 = CurtainPanel("CP-02", 1.8, 3.0)
panel_03 = CurtainPanel.from_imperial("CP-03", 5.0, 10.0)
panel_04 = CurtainPanel.from_imperial("CP-04", 4.0, 9.0)

panels = [panel_01, panel_02, panel_03, panel_04]

oversized_panels = [panel for panel in panels if panel.calculate_area() > 4.5]

print("--- OVERSIZED CURTAIN PANELS (AREA > 4.5 m2) ---")
for rank, panel in enumerate(oversized_panels, start=1):
    print(f"[{rank}] {panel}")

print(f"\nOversized Panels Found: {len(oversized_panels)} / {len(panels)}")