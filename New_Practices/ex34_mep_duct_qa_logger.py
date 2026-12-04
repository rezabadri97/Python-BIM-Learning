import logging

logging.basicConfig(
    filename="duct_qa_audit.log",
    level=logging.DEBUG,
    filemode="w",
    format="%(asctime)s | %(levelname)s | %(message)s",
)


class MissingSystemError(Exception):
    pass


class InvalidSystemTypeError(Exception):
    pass


class DuctSegment:
    def __init__(self, duct_id, system_type, airflow_m3s, area_m2):
        self.duct_id = duct_id
        self.system_type = system_type
        self.airflow_m3s = airflow_m3s
        self.area_m2 = area_m2

    @property
    def system_type(self):
        return self._system_type

    @system_type.setter
    def system_type(self, new_type):
        if new_type is None or not str(new_type).strip():
            raise MissingSystemError("'system' parameter is empty")
        cleaned_type = new_type.strip()
        if cleaned_type not in ("Supply", "Return", "Exhaust"):
            raise InvalidSystemTypeError(f"Invalid system type '{cleaned_type}'")
        self._system_type = cleaned_type

    @property
    def airflow_m3s(self):
        return self._airflow_m3s

    @airflow_m3s.setter
    def airflow_m3s(self, value):
        new_value = float(value)
        if new_value < 0:
            raise ValueError(f"Airflow cannot be negative (got {new_value})")
        self._airflow_m3s = new_value

    @property
    def area_m2(self):
        return self._area_m2

    @area_m2.setter
    def area_m2(self, value):
        new_value = float(value)
        if new_value < 0:
            raise ValueError(f"Area cannot be negative (got {new_value})")
        self._area_m2 = new_value

    def calculate_velocity(self):
        return round(self.airflow_m3s / self.area_m2, 2)

    def __str__(self):
        return (
            f"Duct {self.duct_id} | System: {self.system_type} | "
            f"Airflow: {self.airflow_m3s} m3/s | Area: {self.area_m2} m2 | "
            f"Velocity: {self.calculate_velocity()} m/s"
        )


raw_ducts = [
    {"id": "DCT-101", "system": "Supply", "airflow": "1.2", "area": "0.25"},
    {"id": "DCT-102", "system": "", "airflow": "0.8", "area": "0.2"},
    {"id": "DCT-103", "system": "Cooling", "airflow": "1.5", "area": "0.3"},
    {"id": "DCT-104", "system": "Return", "airflow": "0.9", "area": "0"},
    {"id": "DCT-105", "system": "Exhaust", "airflow": "-0.5", "area": "0.2"},
    {"id": "DCT-106", "system": "Supply", "airflow": "N/A", "area": "0.25"},
    {"id": "DCT-107", "system": "Return", "airflow": "1.1"},
    {"id": "DCT-108", "system": "Exhaust", "airflow": "1.8", "area": "0.3"},
]

valid_ducts = []
processed_count = 0

logging.info("=== MEP Duct QA Audit Started ===")

for raw in raw_ducts:
    duct_id = raw.get("id", "UNKNOWN")
    logging.debug(f"Processing duct: {duct_id}")

    try:
        duct = DuctSegment(duct_id, raw["system"], raw["airflow"], raw["area"])
        velocity = duct.calculate_velocity()
    except MissingSystemError as e:
        logging.warning(f"{duct_id}: {e}")
    except InvalidSystemTypeError as e:
        logging.error(f"{duct_id}: {e}")
    except ZeroDivisionError:
        logging.error(f"{duct_id}: Area cannot be zero when calculating velocity")
    except ValueError as e:
        logging.error(f"{duct_id}: Invalid numeric value - {e}")
    except KeyError as e:
        logging.error(f"{duct_id}: Missing required key {e}")
    else:
        valid_ducts.append(duct)
        logging.info(f"{duct_id}: Validated successfully (Velocity: {velocity} m/s)")
    finally:
        processed_count += 1
        logging.debug(f"Finished processing {duct_id}")

sorted_ducts = sorted(
    valid_ducts,
    key=lambda duct: duct.calculate_velocity(),
    reverse=True,
)

failed_count = processed_count - len(valid_ducts)
logging.info(
    f"=== Audit Finished | Processed: {processed_count} | "
    f"Valid: {len(valid_ducts)} | Failed: {failed_count} ==="
)

print("--- VALID MEP DUCTS (SORTED BY VELOCITY) ---")
for rank, duct in enumerate(sorted_ducts, start=1):
    print(f"[{rank}] {duct}")

print(
    f"\nSummary -> Processed: {processed_count} | "
    f"Valid: {len(valid_ducts)} | Failed: {failed_count}"
)
print("Full audit log saved to: duct_qa_audit.log")