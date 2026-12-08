from pathlib import Path
from openpyxl import Workbook

out = Path(__file__).parent / "data" / "sample.xlsx"
out.parent.mkdir(exist_ok=True)
wb = Workbook()
ws = wb.active
ws.title = "Records"
ws.append(["Name", "Email", "Phone", "Message"])
ws.append(["Aman Ansari", "aman@example.com", "9876543210", "First demo record"])
ws.append(["Sample User", "sample@example.com", "9123456780", "Second demo record"])
wb.save(out)
print(f"Sample workbook created: {out}")
