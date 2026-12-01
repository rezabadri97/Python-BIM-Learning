# Exercise 25: Facade Windows Audit (Class Attribute, @property Guard & Sorting)


class Window:
    glazing_type = "Double Glazed"

    def __init__(self, element_id, level, width_m, height_m):
        self.element_id = element_id
        self.level = level
        self._width_m = width_m
        self.height_m = height_m

    @property
    def width_m(self):
        return self._width_m

    @width_m.setter
    def width_m(self, new_width):
        if new_width <= 0:
            print(
                f"[WARNING] Window {self.element_id}: "
                f"Width must be > 0. Update rejected ({new_width} m)."
            )
        else:
            self._width_m = new_width

    def calculate_area(self):
        return round(self._width_m * self.height_m, 2)

    def __str__(self):
        return (
            f"Window {self.element_id} | Level: {self.level} | "
            f"{self.width_m}m x {self.height_m}m | "
            f"Area: {self.calculate_area()} m2 | Glass: {self.glazing_type}"
        )


# 1. Create window objects
window_01 = Window("W-101", "L01", 1.5, 2.0)
window_02 = Window("W-102", "L01", 2.4, 2.2)
window_03 = Window("W-201", "L02", 1.2, 1.8)
window_04 = Window("W-202", "L02", 3.0, 2.0)

windows_list = [window_01, window_02, window_03, window_04]

# 2. Test property guard on W-201
window_03.width_m = -0.5

# 3. Update glazing type for all windows at once (Class Attribute)
Window.glazing_type = "Triple Glazed"

# 4. Sort from largest area to smallest
sorted_windows = sorted(
    windows_list,
    key=lambda win: win.calculate_area(),
    reverse=True,
)

# 5. Print ranked report and total area
total_area = 0.0

print("\n--- FACADE WINDOWS REPORT ---")
for rank, win in enumerate(sorted_windows, start=1):
    print(f"[{rank}] {win}")
    total_area += win.calculate_area()

print(f"\nTotal Glazing Area: {round(total_area, 2)} m2")