# Exercise 26: Drawing Package Composition, *args Generator & Status Counter


class Sheet:
    def __init__(self, sheet_number, title, discipline, status):
        self.sheet_number = sheet_number
        self.title = title
        self.discipline = discipline
        self.status = status

    def __str__(self):
        return (
            f"{self.sheet_number} - {self.title} | "
            f"Discipline: {self.discipline} | Status: {self.status}"
        )


class DrawingPackage:
    def __init__(self, name):
        self.name = name
        self.sheets = []

    def add_sheet(self, sheet):
        self.sheets.append(sheet)

    def filter_by_disciplines(self, *disciplines):
        for sheet in self.sheets:
            if sheet.discipline in disciplines:
                yield sheet

    def count_approved(self):
        approved_count = 0
        for sheet in self.sheets:
            if sheet.status == "Approved":
                approved_count += 1
        return approved_count


package_01 = DrawingPackage("Tender_Rev01")

sheet_01 = Sheet("A-101", "Ground Floor Plan", "ARC", "Approved")
sheet_02 = Sheet("S-201", "Foundation Plan", "STR", "Approved")
sheet_03 = Sheet("M-301", "HVAC Layout", "MEP", "Draft")
sheet_04 = Sheet("A-102", "North Elevation", "ARC", "Draft")

package_01.add_sheet(sheet_01)
package_01.add_sheet(sheet_02)
package_01.add_sheet(sheet_03)
package_01.add_sheet(sheet_04)

selected_sheets = package_01.filter_by_disciplines("ARC", "STR")

print(f"--- DRAWING PACKAGE: {package_01.name} (ARC & STR) ---")
for rank, sheet in enumerate(selected_sheets, start=1):
    print(f"[{rank}] {sheet}")

print(f"\nTotal Sheets in Package: {len(package_01.sheets)}")
print(f"Approved Sheets Count: {package_01.count_approved()}")