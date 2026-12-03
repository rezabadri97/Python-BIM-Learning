import logging

logging.basicConfig(
    filename="sheet_qa_audit.log",
    level=logging.DEBUG,
    filemode="w",
    format="%(asctime)s | %(levelname)s | %(message)s",
)


class EmptyParameterError(Exception):
    pass


class InvalidSheetNumberError(Exception):
    pass


class RevitSheet:
    def __init__(self, sheet_number, drawn_by, revision):
        self.sheet_number = sheet_number
        self.drawn_by = drawn_by
        self.revision = revision

    @property
    def sheet_number(self):
        return self._sheet_number

    @sheet_number.setter
    def sheet_number(self, new_number):
        if new_number.startswith(("A-", "S-", "M-")):
            self._sheet_number = new_number
        else:
            raise InvalidSheetNumberError(
                f"Invalid sheet number format (got '{new_number}')"
            )

    @property
    def drawn_by(self):
        return self._drawn_by

    @drawn_by.setter
    def drawn_by(self, new_designer):
        if not new_designer or not str(new_designer).strip():
            raise EmptyParameterError("'drawn_by' parameter is empty")
        self._drawn_by = new_designer.strip()

    @property
    def revision(self):
        return self._revision

    @revision.setter
    def revision(self, new_value):
        new_revision = int(new_value)
        if new_revision < 0:
            raise ValueError(f"Revision must be >= 0 (got {new_revision})")
        self._revision = new_revision

    def __str__(self):
        return (
            f"Sheet {self.sheet_number} | Drawn By: {self.drawn_by} | "
            f"Rev: {self.revision}"
        )


raw_sheets = [
    {"sheet_number": "A-101", "drawn_by": "Reza", "revision": "2"},
    {"sheet_number": "S-201", "drawn_by": "", "revision": "1"},
    {"sheet_number": "X-999", "drawn_by": "Sara", "revision": "0"},
    {"sheet_number": "M-301", "drawn_by": "Ali", "revision": "-1"},
    {"sheet_number": "A-102", "drawn_by": "Nima", "revision": "RevA"},
    {"sheet_number": "S-202", "drawn_by": "Mina"},
    {"sheet_number": "M-302", "drawn_by": "Reza", "revision": "3"},
]

valid_sheets = []
processed_count = 0

logging.info("=== Revit Sheet QA Script Started ===")

for raw in raw_sheets:
    sheet_num = raw.get("sheet_number", "UNKNOWN")
    logging.debug(f"Processing row for sheet: {sheet_num}")

    try:
        sheet = RevitSheet(sheet_num, raw["drawn_by"], raw["revision"])
    except EmptyParameterError as e:
        logging.warning(f"{sheet_num}: {e} (Skipped for BIM Coordinator review)")
    except InvalidSheetNumberError as e:
        logging.error(f"{sheet_num}: {e}")
    except ValueError as e:
        logging.error(f"{sheet_num}: Invalid revision value - {e}")
    except KeyError as e:
        logging.error(f"{sheet_num}: Missing required key {e}")
    else:
        valid_sheets.append(sheet)
        logging.info(f"{sheet_num}: Validated successfully (Rev {sheet.revision})")
    finally:
        processed_count += 1
        logging.debug(f"Finished processing {sheet_num}")

failed_count = processed_count - len(valid_sheets)
logging.info(
    f"=== QA Finished | Processed: {processed_count} | "
    f"Valid: {len(valid_sheets)} | Failed: {failed_count} ==="
)

print("--- VALID REVIT SHEETS ---")
for rank, sheet in enumerate(valid_sheets, start=1):
    print(f"[{rank}] {sheet}")

print(
    f"\nSummary -> Processed: {processed_count} | "
    f"Valid: {len(valid_sheets)} | Failed: {failed_count}"
)
print("Full audit log saved to: sheet_qa_audit.log")