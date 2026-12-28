import openpyxl, csv, copy

wb = openpyxl.load_workbook('/mnt/user-data/outputs/Betty_Evangelos_PMS_Task_List.xlsx')
ws = wb['PMS Maintenance Schedule']

last_row = ws.max_row
template_styles = {}
for c in range(1, 13):
    cell = ws.cell(row=last_row, column=c)
    template_styles[c] = {
        'font': copy.copy(cell.font),
        'fill': copy.copy(cell.fill),
        'border': copy.copy(cell.border),
        'alignment': copy.copy(cell.alignment),
        'number_format': cell.number_format,
    }

jobs = [
    ('/home/claude/evg_round3/ev_m019/extraction.csv', 'EVANGELOS', 'M3-19'),
    ('/home/claude/evg_round3/ev_m017/extraction.csv', 'EVANGELOS', 'M0-17'),
    ('/home/claude/evg_round3/ev_m018/extraction.csv', 'EVANGELOS', 'M0-18'),
    ('/home/claude/betty_round3/bt_valve_remote/extraction.csv', 'BETTY', 'P-20'),
    ('/home/claude/betty_round3/bt_valve_instr/extraction.csv', 'BETTY', 'P-20'),
]

total_added = 0
for csv_path, vessel, manual_ref in jobs:
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    for row in rows:
        r = ws.max_row + 1
        values = [
            vessel,
            manual_ref,
            row['Division'],
            row['Machinery Type'],
            row['Make and Model'],
            row['Component Code'],
            row['Component'],
            row['Maintenance Job'],
            row['Interval'],
            row['Description'],
            row['Manual Page'],
            row['Source File'],
        ]
        for c, val in enumerate(values, start=1):
            cell = ws.cell(row=r, column=c, value=val)
            st = template_styles[c]
            cell.font = copy.copy(st['font'])
            cell.fill = copy.copy(st['fill'])
            cell.border = copy.copy(st['border'])
            cell.alignment = copy.copy(st['alignment'])
            cell.number_format = st['number_format']
        total_added += 1

print("Added rows:", total_added)
print("New max row:", ws.max_row)
wb.save('/home/claude/merge3/master.xlsx')
