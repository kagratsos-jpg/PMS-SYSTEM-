import openpyxl, re, csv

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
wb = openpyxl.load_workbook(SRC, data_only=True)
ws = wb["PMS Maintenance Schedule"]
headers = [c.value for c in ws[1]]
assert headers == ['Vessel','Manual Ref','Division','Machinery Type','Make and Model','Component Code','Component','Maintenance Job','Interval','Description','Manual Page','Source File'], headers

rows = []
for r in ws.iter_rows(min_row=2, values_only=True):
    rows.append(dict(zip(headers, r)))
print("total rows:", len(rows))

WORD_NUM = {
    'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,
    'eleven':11,'twelve':12,'thirteen':13,'fourteen':14,'fifteen':15,'sixteen':16,
    'eighteen':18,'twenty':20,'thirty':30,'forty':40,'fifty':50,'sixty':60,'ninety':90
}

def extract_number(s, context):
    # prefer a parenthetical digit e.g. "six (6)"
    m = re.search(r'\((\d+)\)', context)
    if m:
        return int(m.group(1))
    m = re.search(r'(\d+(?:[.,]\d+)?)', s)
    if m:
        return float(m.group(1).replace(',', ''))
    for w, n in WORD_NUM.items():
        if re.search(r'\b'+w+r'\b', s):
            return n
    return None

def normalize_interval(raw, description=""):
    if raw is None:
        text = ""
    else:
        text = str(raw)
    full = (text + " " + (description or "")).lower()
    t = text.lower()

    # already-simple numeric (pure hours number, e.g. from xlsx numeric cell)
    if isinstance(raw, (int, float)):
        n = raw
        if n == int(n):
            n = int(n)
        return f"{n} Hours"

    # vague / condition-based
    if re.search(r'as (required|needed|necessary)|when (necessary|required|due)|condition.?based|based on (condition|observation)|if (detected|necessary|needed)|upon inspection|if (leak|fault|wear)', t):
        return "Based on Observation"

    # hours / running hours (incl. "hrs" abbreviation)
    m = re.search(r'(\d[\d,]*)\s*(?:running |operating |service )?(?:hours?|hrs?\.?)\b', t)
    if m:
        return f"{m.group(1).replace(',', '')} Hours"

    # yearly phrasing without digits
    if re.search(r'\byearly\b|annual(ly)?\b|once (a|every|each) year|per year|p\.?a\.?\b', t) and not re.search(r'\d', t):
        return "1 Year"
    # years (incl. "yr"/"yrs" abbreviation)
    m = re.search(r'(\d+)\s*(?:\.5)?\s*(?:years?|yrs?\.?)\b', t)
    if m:
        return f"{m.group(1)} Years" if int(m.group(1)) != 1 else "1 Year"
    m = re.search(r'every\s+([a-z]+)\s+\(?\d*\)?\s*(?:years?|yrs?\.?)\b', t)
    if m:
        n = WORD_NUM.get(m.group(1))
        if n:
            return f"{n} Years" if n != 1 else "1 Year"

    # months
    if re.search(r'\bmonthly\b', t):
        return "1 Month"
    m = re.search(r'(\d+)\s*months?', t)
    if m:
        n = int(m.group(1))
        if n % 12 == 0 and n >= 12:
            yrs = n // 12
            return f"{yrs} Years" if yrs != 1 else "1 Year"
        return f"{n} Months" if n != 1 else "1 Month"
    m = re.search(r'every\s+([a-z\-]+)\s*\(?\d*\)?\s*months?', t)
    if m:
        n = WORD_NUM.get(m.group(1).split('-')[0])
        if n:
            return f"{n} Months" if n != 1 else "1 Month"
    m = re.search(r'(\d+)[\-\s]monthly', t)
    if m:
        return f"{m.group(1)} Months"

    # weeks
    if re.search(r'\bweekly\b|once a week', t):
        return "1 Week"
    m = re.search(r'(\d+)\s*weeks?', t)
    if m:
        return f"{m.group(1)} Weeks" if int(m.group(1)) != 1 else "1 Week"
    m = re.search(r'every\s+([a-z]+)\s*\(?\d*\)?\s*weeks?', t)
    if m:
        n = WORD_NUM.get(m.group(1))
        if n:
            return f"{n} Weeks" if n != 1 else "1 Week"

    # days
    if re.search(r'\bdaily\b|every day', t):
        return "1 Day"
    m = re.search(r'(\d+)\s*days?', t)
    if m:
        return f"{m.group(1)} Days" if int(m.group(1)) != 1 else "1 Day"

    # quarters / semi-annual
    if re.search(r'quarterly|every quarter', t):
        return "3 Months"
    if re.search(r'semi.?annual|bi.?annual|twice a year', t):
        return "6 Months"
    if re.search(r'fortnightly|bi.?weekly', t):
        return "2 Weeks"
    if re.search(r'bi.?monthly', t):
        return "2 Months"

    # continuous/every watch/shift
    if re.search(r'every watch|continuous|each shift|every shift|each voyage|before (departure|sailing)|after (arrival|departure)', t):
        return "Based on Observation"

    # 'once' alone, or 'at each' / 'during dry.?dock' / 'dry docking'
    if re.search(r'dry.?dock', t):
        return "5 Years"
    if re.search(r'on installation|once only|one.?time|at commissioning', t):
        return "Based on Observation"

    if not t.strip():
        return "Based on Observation"

    return "Based on Observation"


JOB_RULES = [
    (r'\boverhaul', 'Overhaul'),
    (r'\brecondition', 'Recondition'),
    (r'\bretighten', 'Retighten'),
    (r'\breplace|\brenew\b|\bexchange\b|\breplacement', 'Replace'),
    (r'\boil\b.*\b(chang|renew)|\b(chang|renew)\w*.*\boil\b', 'Change Oil'),
    (r'\bhydraulic (fluid|oil)\b.*\bchang|\bchang\w*.*\bhydraulic (fluid|oil)', 'Change Hydraulic Oil'),
    (r'\bcalibrat', 'Calibrate'),
    (r'\blubricat|\bgreas|\brelubricat', 'Lubricate'),
    (r'\buse\b.*\b(lubricant|grease|hydraulic oil|mineral oil)', 'Lubricate'),
    (r'\bdescale', 'Descale'),
    (r'\btorque|\btighten', 'Tighten'),
    (r'\bdrain\b', 'Drain'),
    (r'\bflush|\bwash|\brinse', 'Clean'),
    (r'\bclean(?!ing points)', 'Clean'),
    (r'\bdisassembl', 'Disassemble'),
    (r'\breassembl', 'Reassemble'),
    (r'\btroubleshoot', 'Troubleshoot'),
    (r'\brepair', 'Repair'),
    (r'\brecharge|\bcharge\b', 'Recharge'),
    (r'\bdefrost', 'Defrost'),
    (r'\bsample|\banaly[sz]', 'Analyze Sample'),
    (r'\brotate\b', 'Rotate'),
    (r'\bblow.?down|\bbottom blow|\bsurface blow', 'Blow Down'),
    (r'\bremove (ash|slag|soot|deposit)|\bremoving of (ash|slag|soot)', 'Remove Deposits'),
    (r'\bbleed\b', 'Bleed Air/Fluid'),
    (r'\bfeed rate', 'Adjust Feed Rate'),
    (r'running.?in', 'Run-In Procedure'),
    (r'\bpaint\b', 'Apply Paint/Coating'),
    (r'\bpreserv|\blay.?up\b|\bstorage\b', 'Preserve for Storage'),
    (r'\bprotect\b', 'Apply Protection'),
    (r'\btop.?up|\bkeep.*mark|\bfill up|\breplenish|\bpour\b', 'Top Up'),
    (r'\bavoid\b|\bkeep (clear|valves closed)|\bdo not\b', 'Operating Precaution'),
    (r'\bstep\b', 'Staged Maintenance'),
    (r'\bcontrol\b', 'Check Condition'),
    (r'\bverify|\bconfirm|\bmonitor|\bsupervis', 'Check Condition'),
    (r'\bexamine', 'Inspect'),
    (r'\binspect', 'Inspect'),
    (r'\bcheck', 'Check Condition'),
    (r'\btest\b|\btesting', 'Test'),
    (r'\bmeasure', 'Measure'),
    (r'\badjust|\breadjust|\brelearn', 'Adjust'),
    (r'\brecord|\bsubmit|\blog\b', 'Record Reading'),
    (r'\bopen\b', 'Open'),
    (r'\bswitch off|\bturn off|\bshut down|\bshut off', 'Switch Off'),
    (r'\bplug\b', 'Plug/Repair'),
    (r'\bchange\b', 'Change'),
]

TRAIL_STOPWORDS = {'of','to','is','the','a','an','and','or','for','that','with','from',
                    'on','in','at','by','as','during','when','if','no','not','so','be'}

JOB_ACRONYMS = {'LO','FO','FW','SW','VIT','CO2','UV','AC','DC','ISO'}

def _job_case_word(w):
    core = re.sub(r'[^A-Za-z]', '', w)
    if not core:
        return w
    if core.upper() in JOB_ACRONYMS:
        return w.upper()
    if any(ch.isdigit() for ch in w):
        return w
    parts = w.split('-')
    out = []
    for p in parts:
        if p.isalpha():
            out.append(p[:1].upper() + p[1:].lower())
        else:
            out.append(p)
    return '-'.join(out)

def _strip_parens(s):
    return re.sub(r'\([^)]*\)', ' ', s)

def normalize_job(raw):
    if not raw:
        return "Check Condition"
    raw_str = str(raw)
    stripped = _strip_parens(raw_str)
    t = stripped.lower()
    if not t.strip():
        t = raw_str.lower()
    for pattern, label in JOB_RULES:
        if re.search(pattern, t):
            return label
    # fallback: smart truncate, trimming trailing filler words
    words = re.findall(r"[A-Za-z][A-Za-z'\-]*", stripped) or re.findall(r"[A-Za-z][A-Za-z'\-]*", raw_str)
    if not words:
        return "Check Condition"
    chunk = words[:5]
    while len(chunk) > 1 and chunk[-1].lower() in TRAIL_STOPWORDS:
        chunk = chunk[:-1]
    return " ".join(_job_case_word(w) for w in chunk)

def simplify_months_to_years(interval):
    import re as _re
    m = _re.match(r'^(\d+) Months$', interval)
    if m:
        n = int(m.group(1))
        if n % 12 == 0:
            yrs = n // 12
            return f"{yrs} Years" if yrs != 1 else "1 Year"
    return interval

import sys
sys.path.insert(0, '/home/claude/manual_claude')
from title_clean import pdf_reference_title

out = []
for r in rows:
    interval = normalize_interval(r.get('Interval'), r.get('Description'))
    interval = simplify_months_to_years(interval)
    job = normalize_job(r.get('Maintenance Job'))
    ref_title = pdf_reference_title(r.get('Source File'), r.get('Manual Ref'), r.get('Machinery Type'), r.get('Make and Model'))
    out.append({
        'Vessel': r.get('Vessel'),
        'Manual Ref': r.get('Manual Ref'),
        'Division': r.get('Division'),
        'Machinery Type': r.get('Machinery Type'),
        'Make and Model': r.get('Make and Model'),
        'Component Code': r.get('Component Code'),
        'Component': r.get('Component'),
        'Sub Component': None,
        'Maintenance Job': job,
        'Interval': interval,
        'Description': r.get('Description'),
        'Manual Page': r.get('Manual Page'),
        'Source File': r.get('Source File'),
        'PDF Reference Title': ref_title,
    })

with open('/home/claude/manual_claude/manual_claude.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)

print("wrote", len(out), "rows")

# quick distribution check
from collections import Counter
job_counts = Counter(o['Maintenance Job'] for o in out)
interval_counts = Counter(o['Interval'] for o in out)
print("Top job labels:", job_counts.most_common(20))
print("Num distinct job labels:", len(job_counts))
print("Top interval labels:", interval_counts.most_common(20))
print("Num distinct interval labels:", len(interval_counts))
