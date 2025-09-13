import openpyxl
from openpyxl import Workbook
import uuid
import os

# Create a new workbook
wb = Workbook()
ws = wb.active
ws.title = "FormattedData"

# Add some basic data
headers = ["Product", "Q1", "Q2", "Q3", "Q4"]
ws.append(headers)

# Add sample data rows
for i in range(1, 11):
    row_data = [f"Product {i}"] + [100 * i + j for j in range(4)]
    ws.append(row_data)

# Create a file with .bas extension containing just the macro code
random_filename = f"format_macro_{uuid.uuid4().hex[:8]}.bas"

# Save the macro code to the .bas file
with open(f"/workspace/{random_filename}", 'w') as f:
    with open('/workspace/format_sheet_macro.vba', 'r') as macro_file:
        f.write(macro_file.read())

print(f"VBA macro saved as: {random_filename}")