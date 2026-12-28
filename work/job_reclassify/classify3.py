import openpyxl, re, shutil

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/job_reclassify/out3.xlsx"
shutil.copy(SRC, OUT)

wb = openpyxl.load_workbook(OUT, data_only=True)
pms = wb["PMS Maintenance Schedule"]
pms_headers = [c.value for c in pms[1]]
pi = {h:i for i,h in enumerate(pms_headers)}
pms_rows = list(pms.iter_rows(min_row=2, values_only=True))

def rule_match(t):
    if not t or not t.strip():
        return None
    if re.search(r'hydrostatic', t):
        return "Hydrostatic Pressure"
    if re.search(r'\bpaint(ing)?\b|anti.?corrosion coating|apply (external )?(protective |anti.?corrosion )?coating', t) and not re.search(r'rust.?prevent(ing|ive)? oil|preservative oil', t):
        return "Paint"
    if re.search(r'\b(renew|change|replace|top.?up)\b.{0,30}\b(oil|lubricant)\b|\b(oil|lubricant)\b.{0,30}\b(renewal|renew|change)\b|\bchange oil\b|\boil renewal\b', t):
        return "Oil Renew"
    if re.search(r'\bcheck\b.{0,20}\b(oil|lubricant)\b.{0,10}\blevel\b|\btop.?up\b.{0,20}\b(oil|lubricant)\b|\b(oil|lubricant) level\b.{0,20}\bcheck\b|\bcheck oil\b', t):
        return "Check Oil"
    if re.search(r'clean.{0,15}(and|&).{0,15}lubricat|lubricat.{0,15}(and|&).{0,15}clean', t):
        return "Cleaning and Lubricating"
    if re.search(r'\bgrease\b|\bgreasing\b|lubricat|\brelubricat|\bsupply (wire rope|rope|gear compound) oil\b|\bapply rope oil\b|\bfeed lubricant\b|\boil moving parts\b', t):
        return "Grease"
    if re.search(r'\bdrain(ing)?\b|\bblow.?down\b|\bbleed\b|\bsludge discharge\b|\bpurge\b|\bair release\b|\bvent(ing)? of (air|trapped air)\b', t):
        return "Draining"
    if re.search(r'\brotate\b.{0,60}(standby|idle|spare)|\bturn\b.{0,60}(standby|idle)|\brotate\b.{0,30}by hand|\bturn\b.{0,30}by hand|\bswitch.?over\b.{0,15}standby|\bchangeover\b.{0,15}(standby|duty)|\bmanual(ly)? (turn|rotate|move|operat)|\bno.?load (engine )?run\b|\bby hand\b.{0,30}(rotate|turn)', t):
        return "Manual movement"
    if re.search(r'\boverhaul|\brecondition|\brebuild|\breassembl|\bdisassembl|\brepair\b|\bfull (service|examination|maintenance service)|\bservice\b', t):
        return "Overhaul"
    if re.search(r'\breplace|\brenew\b|\bexchange|\brenewal\b', t):
        return "Exchange"
    if re.search(r'\bclean\b|\bcleaning\b|\bwipe\b|\bdescal|\bde-scal|\bdeposit|\bsoot blow|\bback.?flush|\bblow.?through\b|\bscale removal\b', t):
        return "Cleaning"
    if re.search(r'\badjust|tighten|\bretension|\bcalibrat|\bset.?pressure|\bzero.?(point|setting)|\bstaged\b|\brun.?in\b|\bfeed rate\b|\bexpand(ing)?\b.{0,15}tube', t):
        return "Adjustment to be carried out"
    return None

def classify(orig_job, desc):
    job_t = (orig_job or "").lower().strip()
    desc_t = (desc or "").lower().strip()
    if job_t:
        r = rule_match(job_t)
        if r:
            return r
        return "Check Condition"   # job field has real content but no action-keyword -> it's an inspect/check-type task
    # job field is blank/empty -> fall back to description
    r = rule_match(desc_t)
    return r or "Check Condition"

wb2 = openpyxl.load_workbook(OUT)
mc2 = wb2["Manual Claude"]
mc_headers = [c.value for c in mc2[1]]
mi = {h:i for i,h in enumerate(mc_headers)}
job_col = mi["Maintenance Job"] + 1

assert mc2.max_row - 1 == len(pms_rows)

from collections import Counter
counts = Counter()
changed = 0
for idx, pr in enumerate(pms_rows):
    r = idx + 2
    new_job = classify(pr[pi['Maintenance Job']], pr[pi['Description']])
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
