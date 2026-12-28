import openpyxl, shutil
from openpyxl.styles import Font

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/fix_rows_out.xlsx"
shutil.copy(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
mc = wb["Manual Claude"]
headers = [c.value for c in mc[1]]
job_col = headers.index("Maintenance Job") + 1
int_col = headers.index("Interval") + 1

# (excel_row, new_job_or_None, new_interval_or_None)
fixes = [
    (359,  "Check Condition", None),               # daily DP check; overhaul is condition-triggered
    (401,  "Check Condition", None),               # daily wiring check; replace only if in doubt
    (404,  None, "Based on Observation"),           # condition-controlled after first week
    (407,  None, "Based on Observation"),           # replace seals of any leaking component
    (1174, None, "Based on Observation"),           # replace when wear limit exceeded
    (1441, None, "Based on Observation"),           # replace triggered by indicator lamp
    (1546, None, "Based on Observation"),
    (1651, None, "Based on Observation"),
    (1756, None, "Based on Observation"),
    (1456, None, "Based on Observation"),           # oil replace per chart/condition, not daily
    (1561, None, "Based on Observation"),
    (1666, None, "Based on Observation"),
    (1771, None, "Based on Observation"),
    (5068, None, "Based on Observation"),           # replace within 1 week of alarm, not routine weekly
    (5266, "Check Condition", None),                # daily check for burnout/leak, not "change oil"
    (5402, None, "Based on Observation"),           # replace triggered by clogging indicator
]

changed = []
for row, new_job, new_int in fixes:
    old_job = mc.cell(row=row, column=job_col).value
    old_int = mc.cell(row=row, column=int_col).value
    if new_job is not None:
        mc.cell(row=row, column=job_col, value=new_job)
    if new_int is not None:
        mc.cell(row=row, column=int_col, value=new_int)
    changed.append((row, old_job, old_int, new_job or old_job, new_int or old_int))

for c in changed:
    print(c)

wb.save(OUT)
print("saved", OUT, "fixes applied:", len(changed))
