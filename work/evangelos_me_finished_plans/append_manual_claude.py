import sys, csv, openpyxl
from copy import copy
sys.path.insert(0, '/home/claude/manual_claude')
import importlib

# import normalize functions without running the whole build.py top-level script
import types
src = open('/home/claude/manual_claude/build.py').read()
# strip the top section that loads SRC workbook & rows & prints, keep only function defs + JOB_RULES etc.
# Simplest: exec the whole module in a namespace pointing SRC to our new file, but skip actually using its 'rows'
ns = {}
# Monkey-patch: redirect to avoid reading at import time issues -> just exec fully, it's cheap, then reuse funcs
exec(compile(src, 'build.py', 'exec'), ns)

normalize_interval = ns['normalize_interval']
normalize_job = ns['normalize_job']
from title_clean import pdf_reference_title
sys.path.insert(0, '/home/claude/manual_claude')
from title_clean import pdf_reference_title as pref_title

OUT = "/home/claude/evangelos_me_finished_plans/master_out.xlsx"
wb = openpyxl.load_workbook(OUT)
mc = wb["Manual Claude"]
mc_headers = [c.value for c in mc[1]]
print(mc_headers)

with open('extracted_rows.csv', newline='', encoding='utf-8') as f:
    new_rows = list(csv.DictReader(f))

last_row = mc.max_row
template_cells = mc[last_row]
start_row = last_row + 1

for i, rec in enumerate(new_rows):
    job = rec['Maintenance Job']
    interval_text = rec['Interval']
    desc = rec['Description']
    norm_job = normalize_job(job)
    norm_interval = normalize_interval(interval_text, desc)
    pdf_title = pref_title(rec['Source File'], rec['Machinery Type'], rec['Manual Ref'])

    out_row = {
        'Vessel': rec['Vessel'], 'Manual Ref': rec['Manual Ref'], 'Division': rec['Division'],
        'Machinery Type': rec['Machinery Type'], 'Make and Model': rec['Make and Model'],
        'Component Code': rec['Component Code'], 'Component': rec['Component'],
        'Sub Component': '', 'Maintenance Job': norm_job, 'Interval': norm_interval,
        'Description': desc, 'Manual Page': rec['Manual Page'], 'Source File': rec['Source File'],
        'PDF Reference Title': pdf_title,
    }
    r = start_row + i
    for ci, h in enumerate(mc_headers, start=1):
        val = out_row.get(h, '')
        cell = mc.cell(row=r, column=ci, value=val)
        tmpl = template_cells[ci-1]
        cell.font = copy(tmpl.font); cell.fill = copy(tmpl.fill)
        cell.border = copy(tmpl.border); cell.alignment = copy(tmpl.alignment)
        cell.number_format = tmpl.number_format

print("Manual Claude rows added:", len(new_rows), "new max_row:", mc.max_row)
wb.save(OUT)
print("saved", OUT)
