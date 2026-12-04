import logging

logging.basicConfig(
    filename="electrical_qa.log",
    level=logging.DEBUG,
    filemode="w",
    format="%(asctime)s | %(levelname)s | %(message)s",
)


class MissingPanelError(Exception):
    pass


class InvalidPanelError(Exception):
    pass


class ElectricalEquipment:
    def __init__(self, equipment_id, panel, power_w, voltage_v):
        self.equipment_id = equipment_id
        self.panel = panel
        self.power_w = power_w
        self.voltage_v = voltage_v

    @property
    def panel(self):
        return self._panel

    @panel.setter
    def panel(self, value):
        if value is None or not str(value).strip():
            raise MissingPanelError("'panel' parameter is empty")
        cleaned_panel = value.strip()
        if not cleaned_panel.startswith(("MDP-", "LP-", "EP-")):
            raise InvalidPanelError(f"Invalid panel prefix '{cleaned_panel}'")
        self._panel = cleaned_panel

    @property
    def power_w(self):
        return self._power_w

    @power_w.setter
    def power_w(self, value):
        new_value = float(value)
        if new_value <= 0:
            raise ValueError(f"Power must be > 0 (got {new_value})")
        self._power_w = new_value

    @property
    def voltage_v(self):
        return self._voltage_v

    @voltage_v.setter
    def voltage_v(self, value):
        new_value = float(value)
        if new_value < 0:
            raise ValueError(f"Voltage cannot be negative (got {new_value})")
        self._voltage_v = new_value

    def calculate_current(self):
        return round(self.power_w / self.voltage_v, 2)

    def __str__(self):
        return (
            f"Equipment {self.equipment_id} | Panel: {self.panel} | "
            f"Power: {self.power_w} W | Voltage: {self.voltage_v} V | "
            f"Current: {self.calculate_current()} A"
        )


raw_equipment = [
    {"id": "EQ-101", "panel": "MDP-01", "power_w": "4400", "voltage_v": "220"},
    {"id": "EQ-102", "panel": "", "power_w": "1500", "voltage_v": "220"},
    {"id": "EQ-103", "panel": "HVAC-01", "power_w": "3000", "voltage_v": "380"},
    {"id": "EQ-104", "panel": "LP-02", "power_w": "2200", "voltage_v": "0"},
    {"id": "EQ-105", "panel": "EP-01", "power_w": "-500", "voltage_v": "220"},
    {"id": "EQ-106", "panel": "LP-03", "power_w": "TBD", "voltage_v": "220"},
    {"id": "EQ-107", "panel": "MDP-02", "power_w": "3800"},
    {"id": "EQ-108", "panel": "EP-02", "power_w": "9500", "voltage_v": "380"},
    {"id": "EQ-109", "panel": "LP-01", "power_w": "1100", "voltage_v": "220"},
]

valid_equipment = []
processed_count = 0

logging.info("=== Electrical Load QA Audit Started ===")

for row in raw_equipment:
    eq_id = row.get("id", "UNKNOWN")
    logging.debug(f"Processing equipment: {eq_id}")

    try:
        eq = ElectricalEquipment(
            eq_id,
            row["panel"],
            row["power_w"],
            row["voltage_v"],
        )
        current_a = eq.calculate_current()
    except MissingPanelError as e:
        logging.warning(f"{eq_id}: {e} (Flagged for BIM Coordinator)")
    except InvalidPanelError as e:
        logging.error(f"{eq_id}: {e}")
    except ZeroDivisionError:
        logging.error(f"{eq_id}: Voltage cannot be zero when calculating current")
    except ValueError as e:
        logging.error(f"{eq_id}: Invalid numeric value - {e}")
    except KeyError as e:
        logging.error(f"{eq_id}: Missing required key {e}")
    else:
        valid_equipment.append(eq)
        logging.info(f"{eq_id}: Validated successfully (Current: {current_a} A)")
    finally:
        processed_count += 1
        logging.debug(f"Finished processing {eq_id}")

sorted_equipment = sorted(
    valid_equipment,
    key=lambda item: item.calculate_current(),
    reverse=True,
)

total_power_kw = round(sum(item.power_w for item in sorted_equipment) / 1000, 2)
failed_count = processed_count - len(valid_equipment)

logging.info(
    f"=== Audit Finished | Processed: {processed_count} | "
    f"Valid: {len(valid_equipment)} | Failed: {failed_count} | "
    f"Total Power: {total_power_kw} kW ==="
)

print("--- VALID ELECTRICAL EQUIPMENT (SORTED BY CURRENT) ---")
for rank, eq in enumerate(sorted_equipment, start=1):
    print(f"[{rank}] {eq}")

print(
    f"\nSummary -> Processed: {processed_count} | Valid: {len(valid_equipment)} | "
    f"Failed: {failed_count} | Total Valid Power: {total_power_kw} kW"
)
print("Full audit log saved to: electrical_qa.log")