import openpyxl, csv, shutil
from openpyxl.styles import Font, PatternFill, Alignment
from copy import copy

MASTER = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/gap_review/out.xlsx"
shutil.copy(MASTER, OUT)
wb = openpyxl.load_workbook(OUT)

files = ['findings_betty_engine.csv','findings_evangelos_engine.csv','findings_george_engine.csv',
         'findings_deckhull.csv','findings_other.csv']
all_rows = []
for f in files:
    with open('/home/claude/gap_review/' + f, newline='', encoding='utf-8') as fh:
        all_rows.extend(list(csv.DictReader(fh)))

print("total findings:", len(all_rows))

# sort for readability: Vessel, Division, Machinery Type, Component
vessel_order = {'BETTY': 0, 'EVANGELOS': 1, 'GEORGE': 2}
all_rows.sort(key=lambda r: (vessel_order.get(r['Vessel'], 9), r['Division'] or '', r['Machinery Type'] or '', r['Component'] or ''))

cols = ['Vessel','Manual Ref','Division','Machinery Type','Make and Model','Component Code',
        'Component','Maintenance Job','Interval','Description','Manual Page','Source File']

sheet_name = "PMS Gaps - Claude Review"
if sheet_name in wb.sheetnames:
    del wb[sheet_name]
ws = wb.create_sheet(sheet_name)

header_font = Font(name="Arial", size=10, bold=True)
header_fill = PatternFill(start_color="FFF9DCA4", end_color="FFF9DCA4", fill_type="solid")  # amber, distinguishes from Manual/Manual Claude's blue
body_font = Font(name="Arial", size=10, bold=False)
conf_fill = {
    'High': PatternFill(start_color="FFF9BEBE", end_color="FFF9BEBE", fill_type="solid"),
    'Medium': PatternFill(start_color="FFF9DCA4", end_color="FFF9DCA4", fill_type="solid"),
    'Low': PatternFill(start_color="FFE0E0E0", end_color="FFE0E0E0", fill_type="solid"),
}
top_align = Alignment(vertical="top", wrap_text=True)

# intro row explaining the sheet
ws.cell(row=1, column=1, value=(
    "This sheet lists maintenance jobs that appear to be MISSING from the main 'PMS Maintenance Schedule' sheet, "
    "based on a review against standard industry / OEM / class-society (DNV-ABS-ClassNK style) planned-maintenance "
    "practice for each machinery type -- NOT extracted from any specific manual. Confidence: High = textbook-standard/"
    "virtually universal for this equipment; Medium = common but depends on model/configuration; Low = worth flagging, "
    "less certain it applies. Review and verify against actual OEM manuals / class requirements before adding to the main schedule."
)).font = Font(name="Arial", size=9, italic=True, color="FF555555")
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(cols))
ws.row_dimensions[1].height = 45
ws.cell(row=1,column=1).alignment = Alignment(vertical="top", wrap_text=True)

header_row = 2
for ci, col in enumerate(cols, start=1):
    c = ws.cell(row=header_row, column=ci, value=col)
    c.font = header_font
    c.fill = header_fill
# extra Confidence column at the end (kept separate/clearly labeled, beyond the core 12 to preserve the triage signal)
conf_col_idx = len(cols) + 1
c = ws.cell(row=header_row, column=conf_col_idx, value="Confidence")
c.font = header_font
c.fill = header_fill

for ri, rec in enumerate(all_rows, start=header_row + 1):
    conf = rec.get('Confidence', '')
    values = [
        rec.get('Vessel'),
        "Not in current PMS \u2014 recommended addition",
        rec.get('Division'),
        rec.get('Machinery Type'),
        rec.get('Make and Model'),
        None,  # Component Code
        rec.get('Component'),
        rec.get('Maintenance Job'),
        rec.get('Interval'),
        rec.get('Rationale'),
        None,  # Manual Page
        "Claude gap analysis \u2014 general industry/class practice, no source manual",
    ]
    for ci, val in enumerate(values, start=1):
        c = ws.cell(row=ri, column=ci, value=val)
        c.font = body_font
        c.alignment = top_align
    cc = ws.cell(row=ri, column=conf_col_idx, value=conf)
    cc.font = body_font
    cc.alignment = Alignment(vertical="top", horizontal="center")
    fill = conf_fill.get(conf)
    if fill:
        for ci in range(1, conf_col_idx + 1):
            ws.cell(row=ri, column=ci).fill = fill

widths = {'A':11.3,'B':24,'C':16,'D':30,'E':25,'F':14,'G':27,'H':20,'I':16,'J':55,'K':14,'L':34,'M':12}
for col_letter, w in widths.items():
    ws.column_dimensions[col_letter].width = w
ws.freeze_panes = "A3"

print("Gap sheet built:", ws.dimensions, "rows:", len(all_rows))
wb.save(OUT)
print("saved", OUT)
