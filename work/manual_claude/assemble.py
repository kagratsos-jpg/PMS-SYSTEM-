import openpyxl, csv, shutil
from openpyxl.styles import Font, PatternFill, Alignment
from copy import copy

MASTER = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
UPLOAD = "/mnt/user-data/uploads/7a3acb95-Betty_PMS_Task_List_version_1.xlsx"
OUT = "/home/claude/manual_claude/out.xlsx"

shutil.copy(MASTER, OUT)
wb = openpyxl.load_workbook(OUT)

# ---- 1. Replace "Manual" sheet with uploaded file's "Manual" sheet ----
up_wb = openpyxl.load_workbook(UPLOAD)
up_ws = up_wb["Manual"]

if "Manual" in wb.sheetnames:
    idx = wb.sheetnames.index("Manual")
    del wb["Manual"]
else:
    idx = len(wb.sheetnames)

new_manual = wb.create_sheet("Manual", idx)

for row in up_ws.iter_rows():
    for cell in row:
        nc = new_manual.cell(row=cell.row, column=cell.column, value=cell.value)
        if cell.has_style:
            nc.font = copy(cell.font)
            nc.fill = copy(cell.fill)
            nc.border = copy(cell.border)
            nc.alignment = copy(cell.alignment)
            nc.number_format = cell.number_format

for key, dim in up_ws.column_dimensions.items():
    new_manual.column_dimensions[key].width = dim.width
for key, dim in up_ws.row_dimensions.items():
    if dim.height:
        new_manual.row_dimensions[key].height = dim.height
new_manual.freeze_panes = "A2"
for mc in up_ws.merged_cells.ranges:
    new_manual.merge_cells(str(mc))

print("Manual sheet replaced:", new_manual.dimensions)

# ---- 2. Build "Manual Claude" sheet ----
with open("/home/claude/manual_claude/manual_claude.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)

cols = ['Vessel','Manual Ref','Division','Machinery Type','Make and Model','Component Code',
        'Component','Sub Component','Maintenance Job','Interval','Description','Manual Page',
        'Source File','PDF Reference Title']

if "Manual Claude" in wb.sheetnames:
    del wb["Manual Claude"]
mc_ws = wb.create_sheet("Manual Claude")

header_font = Font(name="Arial", size=10, bold=True)
header_fill = PatternFill(start_color="FFCDE2FB", end_color="FFCDE2FB", fill_type="solid")
body_font = Font(name="Arial", size=10, bold=False)
top_align = Alignment(vertical="top")

for ci, col in enumerate(cols, start=1):
    c = mc_ws.cell(row=1, column=ci, value=col)
    c.font = header_font
    c.fill = header_fill

for ri, rec in enumerate(data, start=2):
    for ci, col in enumerate(cols, start=1):
        val = rec.get(col)
        if val == "":
            val = None
        elif col in ("Component Code", "Manual Page") and val is not None:
            try:
                fv = float(val)
                val = int(fv) if fv == int(fv) else fv
            except ValueError:
                pass
        c = mc_ws.cell(row=ri, column=ci, value=val)
        c.font = body_font
        c.alignment = top_align

widths = {'A':11.3,'B':30,'C':16,'D':30,'E':25,'F':14,'G':27,'H':14,'I':22,'J':16,'K':40,'L':14,'M':30,'N':45}
for col_letter, w in widths.items():
    mc_ws.column_dimensions[col_letter].width = w
mc_ws.freeze_panes = "A2"

print("Manual Claude sheet built:", mc_ws.dimensions, "rows:", len(data))

# ---- 3. Verify 1:1 row correspondence with PMS Maintenance Schedule ----
pms_ws = wb["PMS Maintenance Schedule"]
pms_headers = [c.value for c in pms_ws[1]]
mismatches = 0
for i, prow in enumerate(pms_ws.iter_rows(min_row=2, values_only=True)):
    pdict = dict(zip(pms_headers, prow))
    rec = data[i]
    if (pdict.get("Vessel") != rec.get("Vessel")
            or str(pdict.get("Component") or "") != str(rec.get("Component") or "")
            or str(pdict.get("Manual Page") or "") != str(rec.get("Manual Page") or "")):
        mismatches += 1
        if mismatches <= 5:
            print("MISMATCH at row", i+2, pdict.get("Vessel"), pdict.get("Component"), "vs", rec.get("Vessel"), rec.get("Component"))
print("Row-alignment check: rows compared =", i+1, "mismatches =", mismatches)

wb.save(OUT)
print("saved", OUT)
