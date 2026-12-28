import re

ACRONYMS = {
    'FO','LO','FW','SW','MGPS','ICCP','BWTS','BWMS','UV','PDF','TRO','NAT','DPS',
    'VIT','HVAC','CO2','AC','DC','VR','HM','OMSM','ECS','ANU','APU','GEORGE','BETTY',
    'EVANGELOS', 'D-G', 'USCG', 'IMO', 'FIT', 'OSV', 'SBH'
}

def _case_part(p):
    if any(ch.isdigit() for ch in p):
        return p
    core = re.sub(r'[^A-Za-z]', '', p)
    if not core:
        return p
    if core.upper() in ACRONYMS:
        return p.upper()
    if len(core) <= 2:
        return p.upper()
    return p[:1].upper() + p[1:].lower()

def _case_word(w):
    parts = w.split('-')
    return '-'.join(_case_part(p) for p in parts)

def clean_title(source_file):
    if not source_file:
        return None
    s = str(source_file).strip()
    s = re.sub(r'\.(pdf|PDF)$', '', s)
    s = re.sub(r'^[0-9a-fA-F]{6,10}-', '', s)
    s = s.replace('_', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s*\.\s*', '. ', s)  # tidy "INC." spacing
    s = re.sub(r'\s+', ' ', s).strip(' .')
    return s

def is_informative(s):
    if not s:
        return False
    if re.fullmatch(r'\d+', s):
        return False
    if re.fullmatch(r'(?i)vol\.?\s*\d+', s.strip()):
        return False
    words = [w for w in re.split(r'\s+', s.strip()) if w]
    if len(words) < 2:
        return False
    if len(s) < 8:
        return False
    return True

def titlecase_smart(s):
    words = s.split(' ')
    return ' '.join(_case_word(w) for w in words if w)

def pdf_reference_title(source_file, manual_ref=None, machinery_type=None, make_model=None):
    cleaned = clean_title(source_file)
    if is_informative(cleaned):
        return titlecase_smart(cleaned)
    # fallback: build from descriptive fields when filename is just a scan number
    bits = [b for b in [machinery_type, manual_ref] if b]
    if bits:
        return " — ".join(str(b) for b in bits)
    return cleaned or (str(source_file) if source_file else None)

if __name__ == "__main__":
    tests = [
        ('00000035.pdf', 'M-60', 'Oil Mist Detector', None),
        ('014c42d8-Maintenance_Manual-samgong.pdf', None, None, None),
        ('18076ba9-M23-1__D-G_FO_2ND_STRAINER_KANAGAWA_KIKI-FINISHED_PLAN_INC._INSTRUCTION_BOOK.pdf', None, None, None),
        ('391f047b-M-41_AIR_RESERVOIR.PDF', None, None, None),
        ('30c5c1c0-3900101_01_6.60.1_Z32570_0639320_en_001.pdf', 'M5-10', 'Expansion Joint', None),
        ('4', 'M-60', 'Oil Mist Detector', None),
        ('3._44.2_Installation_and_maintenance.pdf', None, None, None),
        ('a4455ff4-M-33-1_EXPANSION_JOINT_UNO_KOGYO-FINISHED_PLAN.pdf', None, None, None),
        ('9d10970a-2-1920-G-10_ERMA_FIRST_USCG-IMO_OPERATION__MAINTENANCE_AND_SAFETY_MANUAL.pdf', None, None, None),
    ]
    for t in tests:
        print(t[0], '->', repr(pdf_reference_title(*t)))
