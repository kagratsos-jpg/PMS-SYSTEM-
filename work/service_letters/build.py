import openpyxl, csv, shutil
from openpyxl.styles import Font, PatternFill, Alignment

MASTER = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/service_letters/out.xlsx"
shutil.copy(MASTER, OUT)
wb = openpyxl.load_workbook(OUT)

with open('/home/claude/service_letters/letters.csv', newline='', encoding='utf-8') as f:
    letters = list(csv.DictReader(f))

cols = ['Vessel(s)','Division','Machinery Type','Make and Model','Bulletin/Letter Reference & Title',
        'Issuing Body','Summary / Recommended Action','Source']

sheet_name = "Service Letters - Claude"
if sheet_name in wb.sheetnames:
    del wb[sheet_name]
ws = wb.create_sheet(sheet_name)

header_font = Font(name="Arial", size=10, bold=True)
header_fill = PatternFill(start_color="FFCCE3FD", end_color="FFCCE3FD", fill_type="solid")  # blue
body_font = Font(name="Arial", size=10, bold=False)
top_align = Alignment(vertical="top", wrap_text=True)

ws.cell(row=1, column=1, value=(
    "Manufacturer / class / flag-state service letters, technical bulletins and safety alerts found via web research "
    "that bear on maintenance of equipment fitted on BETTY, EVANGELOS and GEORGE. These are real, published documents "
    "(see Source column for each) -- cross-check their recommendations against the main PMS Maintenance Schedule and "
    "the 'PMS Gaps - Claude Review' sheet, and verify applicability (exact model/serial) before acting."
)).font = Font(name="Arial", size=9, italic=True, color="FF555555")
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(cols))
ws.row_dimensions[1].height = 45
ws.cell(row=1, column=1).alignment = Alignment(vertical="top", wrap_text=True)

header_row = 2
for ci, col in enumerate(cols, start=1):
    c = ws.cell(row=header_row, column=ci, value=col)
    c.font = header_font
    c.fill = header_fill

for ri, rec in enumerate(letters, start=header_row + 1):
    for ci, col in enumerate(cols, start=1):
        c = ws.cell(row=ri, column=ci, value=rec.get(col))
        c.font = body_font
        c.alignment = top_align

widths = {'A':22,'B':14,'C':28,'D':30,'E':40,'F':24,'G':55,'H':40}
for col_letter, w in widths.items():
    ws.column_dimensions[col_letter].width = w
ws.freeze_panes = "A3"

print("Service Letters sheet built:", ws.dimensions, "rows:", len(letters))

# ---- Add a Source column to the existing gap-review sheet, filled in where a finding is backed by one of these bulletins ----
gap_ws = wb["PMS Gaps - Claude Review"]
gap_header_row = 2
headers = [c.value for c in gap_ws[gap_header_row]]
if "Source" not in headers:
    src_col = len(headers) + 1
    c = gap_ws.cell(row=gap_header_row, column=src_col, value="Source")
    c.font = Font(name="Arial", size=10, bold=True)
    c.fill = PatternFill(start_color="FFF9DCA4", end_color="FFF9DCA4", fill_type="solid")
    gap_ws.column_dimensions[openpyxl.utils.get_column_letter(src_col)].width = 40
else:
    src_col = headers.index("Source") + 1

# match rules: (Vessel None=any, Machinery Type substring, Maintenance Job substring) -> source URL
rules = [
    (None, "Main Engine", "Overspeed", "https://man-es.com/services/industries/marine/service-letters (SL2023-740)"),
    (None, "Main Engine", "Oil Mist", "https://manuals.online/schaller-automation/security-sensor/visatron-vn2020/user-manual/1fklq (VISATRON maintenance schedule)"),
    (None, "Main Engine", "Grinding", "https://man-es.com/services/industries/marine/service-letters (SL2022-729)"),
    (None, "Main Engine", "Exhaust Valve", "https://man-es.com/services/industries/marine/service-letters (SL2022-729)"),
    (None, "Turbocharger", None, "https://www.manualslib.com/manual/2660425/Abb-Ht846728.html (ABB Turbocharging O&M manual, periodic maintenance)"),
    (None, "CO2", None, "https://www.mardep.gov.hk/en/msnote/pdf/msin2136anx1.pdf (IMO MSC.1/Circ.1318/Rev.1)"),
    (None, "Fire Extinguishing", None, "https://www.mardep.gov.hk/en/msnote/pdf/msin2136anx1.pdf (IMO MSC.1/Circ.1318/Rev.1)"),
    ("BETTY", "Lifeboat", None, "https://www.lr.org/en/class-news-resources/32-16 ; https://www.lr.org/en/knowledge/class-news/28-13/ (Hyundai Lifeboats TALON II safety notices)"),
    ("BETTY", "Rescue Boat", None, "https://www.lr.org/en/knowledge/class-news/28-13/ (Hyundai Lifeboats TALON II safety notice)"),
    ("EVANGELOS", "Auxiliary Diesel Engine", None, "https://www.scribd.com/document/517326331/GS16-08A (Daihatsu Technical Information GS16-008A)"),
    ("EVANGELOS", "Marine Auxiliary Diesel Engine", None, "https://www.scribd.com/document/517326331/GS16-08A (Daihatsu Technical Information GS16-008A)"),
]

filled = 0
for row in gap_ws.iter_rows(min_row=gap_header_row + 1, max_row=gap_ws.max_row):
    vessel = row[0].value
    machtype = row[3].value or ""
    job = row[7].value or ""
    match_src = None
    for rv, rmt, rjob, src in rules:
        if rv and rv != vessel:
            continue
        if rmt.lower() not in str(machtype).lower():
            continue
        if rjob and rjob.lower() not in str(job).lower():
            continue
        match_src = src
        break
    if match_src:
        cell = gap_ws.cell(row=row[0].row, column=src_col, value=match_src)
        cell.font = Font(name="Arial", size=10)
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        filled += 1

print("Source column added to gap sheet; matched rows:", filled)

wb.save(OUT)
print("saved", OUT)
