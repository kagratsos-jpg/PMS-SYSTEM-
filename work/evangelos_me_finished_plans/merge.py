import openpyxl, csv, shutil
from copy import copy

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/evangelos_me_finished_plans/master_out.xlsx"
shutil.copy(SRC, OUT)

wb = openpyxl.load_workbook(OUT)
ws = wb["PMS Maintenance Schedule"]
headers = [c.value for c in ws[1]]
print(headers)

with open("extracted_rows.csv", newline='', encoding='utf-8') as f:
    new_rows = list(csv.DictReader(f))

last_row = ws.max_row
template_cells = ws[last_row]

start_row = last_row + 1
for i, rec in enumerate(new_rows):
    r = start_row + i
    for ci, h in enumerate(headers, start=1):
        val = rec.get(h, "")
        cell = ws.cell(row=r, column=ci, value=val)
        tmpl = template_cells[ci-1]
        cell.font = copy(tmpl.font)
        cell.fill = copy(tmpl.fill)
        cell.border = copy(tmpl.border)
        cell.alignment = copy(tmpl.alignment)
        cell.number_format = tmpl.number_format

print("rows before:", last_row - 1, "rows added:", len(new_rows), "new max_row:", ws.max_row)
wb.save(OUT)
print("saved", OUT)
