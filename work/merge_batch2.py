import csv, copy
import openpyxl

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
DST = "/home/claude/merge2/master.xlsx"
import os
os.makedirs("/home/claude/merge2", exist_ok=True)

wb = openpyxl.load_workbook(SRC)
ws = wb["PMS Maintenance Schedule"]

jobs = [
    ("geo_f10/extraction.csv", "GEORGE", "GE-F10"),
    ("geo_f12/extraction.csv", "GEORGE", "GE-F12"),
    ("geo_f14/extraction.csv", "GEORGE", "GE-F14"),
    ("geo_f17/extraction.csv", "GEORGE", "GE-F17"),
    ("geo_f20/extraction.csv", "GEORGE", "GE-F20"),
    ("geo_f21/extraction.csv", "GEORGE", "GE-F21"),
    ("geo_f22/extraction.csv", "GEORGE", "GE-F22"),
    ("geo_f27/extraction.csv", "GEORGE", "GE-F27"),
    ("geo_f33/extraction.csv", "GEORGE", "GE-F33"),
    ("geo_f35/extraction.csv", "GEORGE", "GE-F35"),
    ("geo_f36/extraction.csv", "GEORGE", "GE-F36"),
    ("geo_f37/extraction.csv", "GEORGE", "GE-F37"),
    ("geo_f39/extraction.csv", "GEORGE", "GE-F39"),
    ("geo_f51/extraction.csv", "GEORGE", "GE-F51"),
    ("geo_m8/extraction.csv", "GEORGE", "GE-M8"),
    ("evg_extra/ev_m021.csv", "EVANGELOS", "EV-M0-21"),
    ("evg_extra/ev_m505.csv", "EVANGELOS", "EV-M5-05"),
    ("evg_extra/ev_m506.csv", "EVANGELOS", "EV-M5-06"),
]

# template row style = last existing data row
last_row = ws.max_row
template_cells = [ws.cell(row=last_row, column=c) for c in range(1, 13)]

total_added = 0
next_row = last_row + 1
for path, vessel, manual_ref in jobs:
    with open(path, newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        for rec in reader:
            row_values = [
                vessel,
                manual_ref,
                rec["Division"],
                rec["Machinery Type"],
                rec["Make and Model"],
                rec["Component Code"],
                rec["Component"],
                rec["Maintenance Job"],
                rec["Interval"],
                rec["Description"],
                rec["Manual Page"],
                rec["Source File"],
            ]
            for col_idx, val in enumerate(row_values, start=1):
                cell = ws.cell(row=next_row, column=col_idx, value=val)
                tmpl = template_cells[col_idx-1]
                cell.font = copy.copy(tmpl.font)
                cell.fill = copy.copy(tmpl.fill)
                cell.border = copy.copy(tmpl.border)
                cell.alignment = copy.copy(tmpl.alignment)
                cell.number_format = tmpl.number_format
            next_row += 1
            total_added += 1

print("Added rows:", total_added, "New max_row:", ws.max_row if ws.max_row>=next_row-1 else next_row-1)
wb.save(DST)
print("Saved to", DST)
