import csv
import json
import logging
import sys
import time
from pathlib import Path

from openpyxl import load_workbook
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

BASE = Path(__file__).resolve().parent
CONFIG = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
LOG_DIR = BASE / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "automation.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def choose_workbook():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).expanduser().resolve()
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        selected = filedialog.askopenfilename(
            title="Select Excel workbook",
            filetypes=[("Excel workbooks", "*.xlsx")]
        )
        root.destroy()
        if selected:
            return Path(selected)
    except Exception:
        pass
    return Path(input('Enter workbook path (.xlsx): ').strip().strip('"')).expanduser().resolve()

def load_records(workbook):
    if not workbook.is_file() or workbook.suffix.lower() != ".xlsx":
        raise ValueError("Please select an existing .xlsx Excel workbook.")
    sheet = load_workbook(workbook, read_only=True, data_only=True).active
    iterator = sheet.iter_rows(values_only=True)
    headers = [str(v).strip() if v is not None else "" for v in next(iterator, ())]
    required = CONFIG["required_columns"]
    missing = [col for col in required if col not in headers]
    if missing:
        raise ValueError("Missing required Excel columns: " + ", ".join(missing))

    records = []
    for excel_row, values in enumerate(iterator, start=2):
        record = {header: ("" if value is None else str(value).strip())
                  for header, value in zip(headers, values) if header}
        if not any(record.values()):
            continue
        empty = [col for col in required if not record.get(col, "").strip()]
        if empty:
            raise ValueError(f"Excel row {excel_row} has empty values: {', '.join(empty)}")
        records.append((excel_row, record))
    if not records:
        raise ValueError("No data rows found in the workbook.")
    return records

def log_result(row, status, details):
    result_file = LOG_DIR / "results.csv"
    new_file = not result_file.exists()
    with result_file.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if new_file:
            writer.writerow(["excel_row", "status", "details", "timestamp"])
        writer.writerow([row, status, details, time.strftime("%Y-%m-%d %H:%M:%S")])

def main():
    workbook = choose_workbook()
    records = load_records(workbook)

    print(f"\\nLoaded {len(records)} records from {workbook}\\n")
    for index, (row_number, record) in enumerate(records, start=1):
        print(f"Record {index} (Excel row {row_number})")
        for column in CONFIG["required_columns"]:
            print(f"  {column}: {record[column]}")
        print("-" * 48)

    mode = CONFIG.get("site_mode", "demo").lower()
    test_mode = bool(CONFIG.get("test_mode", True))
    if mode not in ("demo", "live"):
        raise ValueError("config.json site_mode must be 'demo' or 'live'.")
    if mode == "live" and not CONFIG.get("target_url"):
        raise ValueError("Set target_url in config.json before live mode.")

    if mode == "demo":
        target = (BASE / "web" / "demo.html").as_uri()
        print("\\nDEMO MODE: opening the included local form.")
    else:
        target = CONFIG["target_url"]
        print("\\nLIVE MODE: authorized website only.")
        if input("Type LIVE to continue: ").strip() != "LIVE":
            print("Cancelled.")
            return

    if test_mode:
        print("TEST MODE: records will be filled but NOT submitted.")
    else:
        print("SUBMISSION MODE: every record requires individual confirmation.")

    if input("\\nStart browser automation? (yes/no): ").strip().lower() != "yes":
        print("Cancelled.")
        return

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(target, wait_until="domcontentloaded")
        if mode == "live":
            input("Sign in manually if required, open the form, then press ENTER here...")

        for position, (row_number, record) in enumerate(records):
            try:
                for column, selector in CONFIG["field_selectors"].items():
                    page.locator(selector).fill(record.get(column, ""))

                print(f"\\nExcel row {row_number} is filled. Review it in the browser.")
                if test_mode:
                    log_result(row_number, "TEST_FILLED_NOT_SUBMITTED", "Test mode; not submitted")
                    print("Not submitted (test mode).")
                else:
                    answer = input("Submit this record? Type YES; anything else skips: ").strip()
                    if answer == "YES":
                        page.locator(CONFIG["submit_selector"]).click()
                        try:
                            page.locator(CONFIG["success_selector"]).wait_for(
                                state="visible", timeout=10000
                            )
                            log_result(row_number, "SUCCESS", "Success indicator observed")
                            print("Success recorded.")
                        except PlaywrightTimeoutError:
                            log_result(row_number, "UNCERTAIN", "No success confirmation; manual check required")
                            print("UNCERTAIN: check the website manually. Automatic retry stopped.")
                            break
                    else:
                        log_result(row_number, "SKIPPED", "User did not confirm")
                        print("Skipped.")
                if position < len(records) - 1:
                    page.goto(target, wait_until="domcontentloaded")
                    if mode == "live":
                        print("Form page reopened. Complete any required navigation manually.")
            except Exception as error:
                logging.exception("Error processing Excel row %s", row_number)
                log_result(row_number, "FAILED", str(error))
                print(f"Row {row_number} failed: {error}")
                if input("Continue to next row? (yes/no): ").strip().lower() != "yes":
                    break

        print(f"\\nResults saved to: {LOG_DIR / 'results.csv'}")
        print(f"Activity log: {LOG_DIR / 'automation.log'}")
        input("Press ENTER to close the browser...")
        browser.close()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\\nStopped by user. Check logs and verify website state before resuming.")
    except Exception as error:
        logging.exception("Fatal error")
        print(f"\\nERROR: {error}")
        input("Press ENTER to exit...")
        raise
