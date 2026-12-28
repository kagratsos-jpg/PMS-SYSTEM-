import openpyxl, shutil

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/fix_round2_out.xlsx"
shutil.copy(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
mc = wb["Manual Claude"]
headers = [c.value for c in mc[1]]
int_col = headers.index("Interval") + 1

# D/G generator component rows: check-number -> full-overhaul-number mismatches (15 rows)
dg_fixes = {
    624: "32000 Hours", 625: "24000 Hours", 630: "24000 Hours", 631: "32000 Hours", 637: "16000 Hours",
    677: "32000 Hours", 678: "24000 Hours", 683: "24000 Hours", 684: "32000 Hours", 690: "16000 Hours",
    730: "32000 Hours", 731: "24000 Hours", 736: "24000 Hours", 737: "32000 Hours", 743: "16000 Hours",
}

# other "picked the wrong (initial/one-off) number instead of the recurring one" fixes
other_fixes = {
    1027: "500 Hours",            # recurring normal-service value, not the 50h commissioning figure
    1124: "Based on Observation", # one-time staged commissioning procedure, not a 2-hour recurring interval
    2026: "100 Hours",            # recurring value, not the 50h first-change figure
    2802: "3 Months",             # routine recurring value, not the 500h post-overhaul first-check figure
    4386: "8000 Hours",           # routine recurring check, not the 4000h new/overhauled-chain figure
    4492: "8000 Hours",           # "subsequently every 8000 hours", not the 500h 1st-check figure
    4742: "8000 Hours",           # "on and after second: <8,000 hours", not the 5000h initial figure
    5770: "3 Years",              # recurring value, not the 200h first-change figure
}

all_fixes = {**dg_fixes, **other_fixes}
changed = []
for row, new_int in all_fixes.items():
    old_int = mc.cell(row=row, column=int_col).value
    mc.cell(row=row, column=int_col, value=new_int)
    changed.append((row, old_int, new_int))

for c in changed:
    print(c)

wb.save(OUT)
print("saved", OUT, "fixes applied:", len(changed))
