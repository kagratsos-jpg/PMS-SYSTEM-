import openpyxl, csv, shutil

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
DST = "/home/claude/merge4/master.xlsx"
import os
os.makedirs("/home/claude/merge4", exist_ok=True)
shutil.copy(SRC, DST)

wb = openpyxl.load_workbook(DST)
ws = wb["PMS Maintenance Schedule"]

header = [c.value for c in ws[1]]
assert header == ['Vessel','Manual Ref','Division','Machinery Type','Make and Model','Component Code','Component','Maintenance Job','Interval','Description','Manual Page','Source File'], header

last_row = ws.max_row
template_cells = ws[last_row]

def copy_style(dst_cell, src_cell):
    dst_cell.font = src_cell.font.copy()
    dst_cell.fill = src_cell.fill.copy()
    dst_cell.border = src_cell.border.copy()
    dst_cell.alignment = src_cell.alignment.copy()
    dst_cell.number_format = src_cell.number_format

jobs = [
    ("/home/claude/geo_round4/bwts/extraction.csv", "GEORGE", "Not in M101 list (BWTS, likely post-build retrofit, as with BETTY)"),
]

added = 0
for csv_path, vessel, manual_ref in jobs:
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            last_row += 1
            values = [
                vessel,
                manual_ref,
                "Engine",  # Division normalized to match BETTY's BWTS convention
                "Ballast Water Treatment System (Electrolysis Type / BWMS)",
                row["Make and Model"] or "ERMA FIRST FIT",
                None,  # Component Code left blank (no official filing code, per BETTY precedent)
                row["Component"],
                row["Maintenance Job"],
                row["Interval"],
                row["Description"],
                row["Manual Page"],
                row["Source File"],
            ]
            for col_idx, val in enumerate(values, start=1):
                cell = ws.cell(row=last_row, column=col_idx, value=val)
                copy_style(cell, template_cells[col_idx-1])
            added += 1

wb.save(DST)
print("Added rows:", added)
print("New max row:", ws.max_row)
