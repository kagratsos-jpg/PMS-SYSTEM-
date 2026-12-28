import openpyxl, shutil

SRC = "/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx"
OUT = "/home/claude/fix_round3_out.xlsx"
shutil.copy(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
mc = wb["Manual Claude"]
headers = [c.value for c in mc[1]]
int_col = headers.index("Interval") + 1
desc_col = headers.index("Description") + 1

def append_note(row, note):
    cur = mc.cell(row=row, column=desc_col).value or ""
    if not cur.rstrip().endswith((".", ")")):
        cur = cur.rstrip() + "."
    mc.cell(row=row, column=desc_col, value=(cur.rstrip() + " " + note).strip())

# --- Part A: genuinely ambiguous (service-type-dependent) rows: keep SHORTEST interval, note the other case ---
ambiguous = {
    853:  (None,        "Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    862:  (None,        "Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    2232: ("8000 Hours","Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    2240: ("8000 Hours","Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    2247: ("8000 Hours","Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    2253: ("8000 Hours","Note: this interval applies to sea-water service; for clean/fresh-water service the manufacturer allows up to every 4 years / 20,000 hours."),
    5351: ("12 Months", "Note: this interval applies to seawater-duty pumps; for fresh-water-duty pumps the applicable interval is every 4 years."),
    5352: ("12 Months", "Note: this interval applies to seawater-duty pumps; for fresh-water-duty pumps the applicable interval is every 4 years."),
}
for row, (new_int, note) in ambiguous.items():
    if new_int:
        old = mc.cell(row=row, column=int_col).value
        mc.cell(row=row, column=int_col, value=new_int)
        print("interval", row, old, "->", new_int)
    append_note(row, note)

# --- Part B: previously-corrected dual-number rows: add post-overhaul/initial guidance note with the other figure ---
guidance = {
    624:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 16,000 hours.",
    625:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    630:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    631:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    637:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 4,000 hours.",
    677:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 16,000 hours.",
    678:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    683:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    684:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    690:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 4,000 hours.",
    730:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 16,000 hours.",
    731:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    736:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    737:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 8,000 hours.",
    743:  "Note: following overhaul, an interim condition check of one (sample) set is recommended at approximately 4,000 hours.",
    1027: "Note: at initial commissioning/fill, change at approximately 50 hours; this interval applies for normal operating service thereafter.",
    2026: "Note: following initial commissioning, the first oil change is at approximately 50 hours; this interval applies for subsequent/recurring changes.",
    2802: "Note: following overhaul/initial operation, a first check is required at approximately 300-500 hours; this interval applies for routine checks thereafter.",
    4386: "Note: following chain renewal/overhaul, checks are required at approximately 500, 1,500 and 4,000 hours; this interval applies for routine checks thereafter.",
    4492: "Note: following initial installation/overhaul, checks are required at approximately 500, 1,000, 2,000 and 4,000 hours; this interval applies for routine checks thereafter.",
    4742: "Note: the initial overhaul/renewal interval following launch is approximately 5,000 hours; this interval applies for subsequent/recurring overhauls.",
    5770: "Note: following initial commissioning/break-in, the first oil change is at approximately 100-200 hours; this interval applies for subsequent/recurring changes.",
}
for row, note in guidance.items():
    append_note(row, note)

wb.save(OUT)
print("saved", OUT)
print("ambiguous rows processed:", len(ambiguous), "| guidance rows processed:", len(guidance))
