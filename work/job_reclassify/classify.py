import openpyxl, re, shutil
from copy import copy

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/job_reclassify/out.xlsx"
shutil.copy(SRC, OUT)

wb = openpyxl.load_workbook(OUT, data_only=True)
pms = wb["PMS Maintenance Schedule"]
pms_headers = [c.value for c in pms[1]]
pi = {h:i for i,h in enumerate(pms_headers)}
pms_rows = list(pms.iter_rows(min_row=2, values_only=True))

def classify(orig_job, desc, division, mach_type):
    job = (orig_job or "")
    d = (desc or "")
    t = (job + " " + d).lower()
    mt = (mach_type or "").lower()

    if re.search(r'hydrostatic', t):
        return "Hydrostatic Pressure"

    if re.search(r'\bpaint(ing)?\b|anti.?corrosion coating|apply (external )?(protective |anti.?corrosion )?coating', t) and not re.search(r'rust.?prevent(ing|ive)? oil|preservative oil', t):
        return "Paint"

    # oil renewal (full change) vs level check/top-up vs grease
    if re.search(r'\b(renew|change|replace)\b.{0,20}\boil\b|\boil\b.{0,20}\b(renewal|renew|change)\b|\bchange oil\b|\boil renewal\b', t):
        return "Oil Renew"
    if re.search(r'\bcheck\b.{0,20}\boil\b.{0,10}\blevel\b|\btop.?up\b.{0,20}\boil\b|\boil level\b.{0,20}\bcheck\b|\bcheck oil\b', t):
        return "Check Oil"

    # cleaning + lubricating combined
    if re.search(r'clean.{0,15}(and|&).{0,15}lubricat|lubricat.{0,15}(and|&).{0,15}clean', t):
        return "Cleaning and Lubricating"

    # grease / lubrication (job text itself, not just component name containing 'lubricator')
    if re.search(r'\bgrease\b|\bgreasing\b', job.lower()) or (re.search(r'\blubricat', job.lower()) and not re.search(r'lubricator\s*$', job.lower())):
        return "Grease"
    if re.search(r'\bsupply (wire rope|rope|gear compound) oil\b|\bapply rope oil\b|\bfeed lubricant\b|\boil moving parts\b', t):
        return "Grease"

    # draining / bleeding / blow-down / purge / sludge discharge / refrigerant extraction
    if re.search(r'\bdrain(ing)?\b|\bblow.?down\b|\bbleed\b|\bsludge discharge\b|\bpurge\b|\bextract\b.{0,20}refrigerant|\bpump down\b.{0,20}refrigerant|\bair release\b|\bvent(ing)? of (air|trapped air)\b', t):
        return "Draining"

    # manual movement - rotate/turn standby equipment, switchover between duty units
    if re.search(r'\brotate\b.{0,25}(standby|idle|spare)|\bturn\b.{0,25}(standby|idle|by hand)|\bswitch.?over\b.{0,15}standby|\bchangeover\b.{0,15}(standby|duty)|\bturn.{0,15}by hand\b|\bmanual(ly)? (turn|rotate|move|operat)|\bno.?load (engine )?run\b', t):
        return "Manual movement"

    # cleaning (general)
    if re.search(r'\bclean\b|\bcleaning\b|\bwipe\b|\bdescal|\bde-scal|\bdeposit|\bsoot blow|\bback.?flush|\bblow.?through\b|\bscale removal\b', t):
        return "Cleaning"

    # replace/renew/exchange -> Exchange, or Parts to be replaces for main engine (Engine division + Main Engine machinery, not auxiliary like turbocharger/governor/pneumatic)
    if re.search(r'\breplace|\brenew|\bexchange|\brenewal\b', t):
        is_main_engine_core = (division or "").strip().lower() == "engine" and re.search(r'^main engine$', mt.strip()) is not None
        return "Parts to be replaces" if is_main_engine_core else "Exchange"

    # adjustment
    if re.search(r'\badjust|\btighten|\bretension|\bcalibrat|\bset.?pressure|\bzero.?(point|setting)|\bstaged\b|\brun.?in\b|\bfeed rate\b', t):
        return "Adjustment to be carried out"

    # overhaul / recondition / rebuild / repair / disassemble/reassemble / full service
    if re.search(r'\boverhaul|\brecondition|\brebuild|\breassembl|\bdisassembl|\brepair|\bfull (service|examination|maintenance service)|\bservice\b', t):
        return "Overhaul"

    # default / everything else (check, inspect, test, measure, monitor, record, verify, leak-detect, troubleshoot, etc.)
    return "Check Condition"

mc = wb["Manual Claude"]
mc_headers = [c.value for c in mc[1]]
mi = {h:i for i,h in enumerate(mc_headers)}
job_col = mi["Maintenance Job"] + 1

wb2 = openpyxl.load_workbook(OUT)  # reopen with formatting (not data_only) for writing
mc2 = wb2["Manual Claude"]

assert mc2.max_row - 1 == len(pms_rows), (mc2.max_row, len(pms_rows))

from collections import Counter
counts = Counter()
changed = 0
for idx, pr in enumerate(pms_rows):
    r = idx + 2
    new_job = classify(pr[pi['Maintenance Job']], pr[pi['Description']], pr[pi['Division']], pr[pi['Machinery Type']])
    old_val = mc2.cell(row=r, column=job_col).value
    if old_val != new_job:
        changed += 1
    mc2.cell(row=r, column=job_col, value=new_job)
    counts[new_job] += 1

print("rows processed:", len(pms_rows))
print("rows changed:", changed)
for k,v in counts.most_common():
    print(v, k)

wb2.save(OUT)
print("saved", OUT)
