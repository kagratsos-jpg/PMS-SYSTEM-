import csv

rows = []

def add(vessel, manual_ref, division, mtype, make_model, comp_code, component, job, interval, desc, page, src):
    rows.append([vessel, manual_ref, division, mtype, make_model, comp_code, component, job, interval, desc, page, src])

SRC = "632bd635-M1-03_Main_Engine_List_of_Finished_Plans_6S50MC-C7.pdf"
VESSEL = "EVANGELOS"
DIV = "Engine"
RC_MTYPE = "Main Engine Remote Control System"
RC_MODEL = "Nabtesco MG-800 Governor System / Remote Control System"
RC_REF = "74SS48102-01E"

# Page 15 (74SS48102-01E 8/13) - Pneumatic Devices Maintenance Standards
add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Strainer (remote control pneumatic system)",
    "Inspect, clean, and renew strainer/filter elements",
    "6 months: check/clean clogging (also at 1 month after delivery); 1 year: check and clean clogging; 2.5 years: check filter elements for flaws; 5 years: renew elements",
    "The pneumatic strainer should be checked and cleaned for clogging every 6 months (and once at 1 month after delivery), inspected for flaws every 2.5 years, and have its filter elements renewed every 5 years.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Air Filter (remote control pneumatic system)",
    "Drain, clean clogged filter elements, inspect for flaws, and renew elements",
    "Everyday: drain; 6 months: check and clean clogged filter elements; 2.5 years: check filter elements for flaws; 5 years: renew elements",
    "The air filter must be drained daily, with filter elements checked and cleaned for clogging every 6 months, inspected for flaws every 2.5 years, and renewed every 5 years.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Reducing Valve (remote control pneumatic system)",
    "Check valve for dust/flaws, clean supply/exhaust valve, renew diaphragm/assembly/O-rings",
    "1 year: check supply/exhaust valve for dust or flaws; 2.5 years: check diaphragm and clean supply/exhaust valve; sliding portions renewed every 5 years, fixed portions every 7-8 years (piston type renewed after checking progress)",
    "The reducing valve's supply/exhaust valve is checked annually for dust or flaws, the diaphragm is checked/cleaned every 2.5 years, and the diaphragm, valve assembly and O-rings are renewed on a 5-year (sliding) or 7-8 year (fixed) cycle.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Solenoid Valve (remote control pneumatic system)",
    "Overhaul and grease, overhaul/clean/grease spools, renew rubber parts",
    "1 year: overhaul and grease (clean or renew rusted parts); 2.5 years: overhaul, clean, and grease spools; sliding portions renewed every 5 years, fixed portions every 7-8 years",
    "The solenoid valve is overhauled and greased annually, with spools overhauled, cleaned and greased every 2.5 years, and rubber parts renewed on a 5-year (sliding) or 7-8 year (fixed) cycle.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Air Cylinder (remote control pneumatic system)",
    "Overhaul and grease, overhaul/clean/grease spools and renew O-rings, renew rubber parts",
    "6 months: overhaul and grease (clean or renew rusted parts); 1 year: overhaul, clean, and grease spools, renew O-rings for sliding portions; fixed portions renewed every 7-8 years",
    "The air cylinder is overhauled and greased every 6 months, with spools overhauled/cleaned/greased and sliding O-rings renewed annually, and fixed-portion rubber parts renewed every 7-8 years.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Changeover Valve (remote control pneumatic system)",
    "Overhaul and grease, overhaul/clean/grease spools, renew rubber parts",
    "1 year: overhaul and grease (clean or renew rusted parts); 2.5 years: overhaul, clean, and grease spools; sliding portions renewed every 5 years, fixed portions every 7-8 years",
    "The changeover valve is overhauled and greased annually, with spools overhauled/cleaned/greased every 2.5 years, and rubber parts renewed on a 5-year (sliding) or 7-8 year (fixed) cycle.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Control Valve (Maneuvering handle)",
    "Check supply/exhaust valve for dust/flaws, clean, renew diaphragm/assembly/O-rings",
    "1 year: check supply/exhaust valve for dust or flaws; 2.5 years: check diaphragm and clean supply/exhaust valve; sliding portions renewed every 5 years, fixed portions every 7-8 years",
    "The maneuvering-handle control valve's supply/exhaust valve is checked annually for dust or flaws, the diaphragm checked/cleaned every 2.5 years, and the diaphragm, valve assembly and O-rings renewed on a 5-year/7-8 year cycle.",
    15, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Speed Control Valve / Safety Valve (Relief Valve)",
    "Overhaul and clean; renew rubber parts based on condition",
    "1 year: overhaul and clean; 5 years: renew rubber parts by checking the condition",
    "The speed control valve and safety/relief valve are overhauled and cleaned annually, with rubber parts renewed every 5 years based on an inspection of their condition.",
    15, SRC)

# Page 18 (74SS48102-01E 11/13) - Electric Devices Maintenance Standards 1/3
add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Auxiliary Relay (Small capacity)",
    "Check insertion for looseness, check/clean contacts, postpone if no problem",
    "1 year: check insertion of relays for looseness; 3 years: check contact condition (carbon adhered) and clean contacts; if no problem, schedule can be postponed and checked every 6 months",
    "Small-capacity auxiliary relays are checked annually for secure insertion, and their contacts inspected and cleaned for carbon buildup every 3 years, with the schedule postponable to 6-month rechecks if no problem is found.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Auxiliary Relay (Large capacity)",
    "Check insertion for looseness, check contacts, renew relays",
    "6 months: check insertion of relays for looseness; 1 year: check for contact condition (carbon adhered) and clean contacts; 3 years: renew relays that directly operate solenoid valves or motors",
    "Large-capacity auxiliary relays are checked every 6 months for secure insertion, have contacts checked/cleaned annually, and relays that directly operate solenoid valves or motors are renewed every 3 years.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Limit Switch (On the engine)",
    "Check for looseness/slip of fixing, clean dirt and dust, renew at 5 years",
    "0.5 year (and at 1 month after delivery): check for looseness or slip of fixing; 1 year: clean dirt and dust; renew at 5 years after delivery and then check every 6 months",
    "Limit switches mounted on the engine are checked for looseness or slip of fixing at 1 month after delivery and then every 6 months, cleaned of dirt and dust annually, and renewed 5 years after delivery with 6-monthly checks thereafter.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Limit Switch (Not on the engine)",
    "Check for looseness/slip of fixing, clean dirt and dust, renew at 5 years",
    "1 year (and at 1 month after delivery): check for looseness or slip of fixing; 1 year: clean dirt and dust; renew at 5 years after delivery and then check every 6 months",
    "Limit switches not mounted on the engine are checked for looseness or slip of fixing at 1 month after delivery and then annually, cleaned of dirt and dust annually, and renewed 5 years after delivery with 6-monthly checks thereafter.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Annunciator",
    "Check insertion for looseness, check/clean contacts, postpone if no problem",
    "1 year: check insertion of relays for looseness; 3 years: check for contact condition (carbon adhered) and clean contacts; if no problem, postpone and check every 6 months",
    "The annunciator's relay insertion is checked annually for looseness, with contacts checked and cleaned for carbon every 3 years, postponable to 6-month rechecks if no problem is found.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Timer",
    "Check insertion for looseness, test timer function, renew fluctuating units",
    "1 year: check insertion of relays for looseness; 3 years: test timer function and renew fluctuating one; 5 years: if no problem on contacts, postpone schedule and check every 6 months",
    "Timers have their relay insertion checked annually for looseness, timer function tested every 3 years with fluctuating units renewed, and the renewal schedule postponable to 6-month checks if no problem is found.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Dimmer (Variable resistor)",
    "Check for smooth light control, check/clean sliding portion, renew if damaged",
    "1 year: check for smooth control of light; 3 years: check sliding portion for dust/carbon and clean; 5 years: renew dimmer with damage on sliding portion",
    "The dimmer is checked annually for smooth light control, its sliding portion checked/cleaned for dust or carbon every 3 years, and the unit renewed every 5 years if the sliding portion is damaged.",
    18, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Voltage Sensing Relay (Meter relay)",
    "Check insertion/dial for looseness or slip, test function, renew or repair fluctuating units",
    "1 year: check insertion of relays for looseness and dial for slip; 3 years: test function and renew fluctuating one (return to NABCO); 5 years: test function and repair or renew fluctuating one",
    "The voltage sensing (meter) relay is checked annually for relay insertion looseness and dial slip, function-tested every 3 years with fluctuating units returned to NABCO for renewal, and tested/repaired or renewed every 5 years.",
    18, SRC)

# Page 19 (74SS48102-01E 12/13) - Electric Devices Maintenance Standards 2/3
add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Switch (remote control electric system)",
    "Check for looseness of screws, check/clean contacts, postpone if no problem",
    "1 year: check for looseness of screws; 3 years: check for contact condition (carbon adhered) and clean contacts; if no problem, postpone and check every 6 months",
    "Switches are checked annually for screw looseness, with contacts checked and cleaned for carbon every 3 years, postponable to 6-month rechecks if no problem is found.",
    19, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Indicator (remote control electric system)",
    "Check for looseness of screws/pipe fittings, repair or renew indicator with error",
    "1 year: check for looseness of screws or pipe fittings; 3 years: repair or renew indicator that has error or fluctuation of indication (repaired by NABCO); if no problem on indication, schedule can be postponed",
    "Indicators are checked annually for loose screws or pipe fittings, and repaired or renewed by NABCO every 3 years if there is error or fluctuation in the indication; the schedule can be postponed if no problem is found.",
    19, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Indicator Lamp",
    "Check function by test switch daily, check for looseness of terminal screws or dust",
    "Every day: check function by test switch; 1 year: check for looseness of terminal screws or dust",
    "Indicator lamps are function-tested daily using the test switch, and checked annually for loose terminal screws or accumulated dust.",
    19, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Buzzer, Bell",
    "Check function by test switch daily, check for looseness of terminal screws or dust, repair/renew when sound changes",
    "Every day: check function by test switch; 1 year: check for looseness of terminal screws or dust; repair or renew when sound is changed",
    "Buzzers and bells are function-tested daily, checked annually for loose terminal screws or dust, and repaired or renewed whenever the sound they produce changes.",
    19, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Pressure Switch / Temperature Switch",
    "Check for looseness of terminals and set value, check/clean contacts, test operation and renew if fluctuating or damaged",
    "0.5 year: check for looseness of terminals and set value; 1 year: check contact condition (carbon adhered) and clean contacts; 2.5 years: test operation and renew switch with fluctuation of setting or damage on contacts",
    "Pressure and temperature switches are checked every 6 months for terminal looseness and correct set value, have contacts checked/cleaned annually, and are operation-tested and renewed every 2.5 years if the setting fluctuates or contacts are damaged.",
    19, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Load Indicator Transmitter / Blade Angle Transmitter",
    "Check bearings, check for spring wear, clean dust/carbon, renew bearings every 5 years",
    "1 year: check for bearings; 3 years: check for wear of springs, check and clean dust (carbon adhered); 5 years: renew only bearings",
    "Load indicator and blade angle transmitters have bearings checked annually, springs checked for wear and cleaned of carbon/dust every 3 years, with bearings renewed (only) every 5 years.",
    19, SRC)

# Page 20 (74SS48102-01E 13/13) - Electric Devices Maintenance Standards 3/3
add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Potentiometer",
    "Check bearings, check ohm value of resistor, renew every 5 years",
    "1 year: check for bearings; 3 years: check for ohm value of resistor; 5 years: renew",
    "Potentiometers have their bearings checked annually, resistor ohm value checked every 3 years, and the unit renewed every 5 years.",
    20, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Fan (control stand/panel cooling fan)",
    "Clean filters, repair or renew when noise is produced",
    "0.5 year: clean filters; 5 years: repair or renew when noise is produced",
    "Control stand/panel cooling fan filters are cleaned every 6 months, and the fan is repaired or renewed on a 5-year cycle or when it becomes noisy.",
    20, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "AC-DC Converter / DC-DC Converter",
    "Renew every 5 years (schedule may be postponed if fitted on printed card)",
    "5 years: renew (schedule can be postponed if fitted on printed card)",
    "AC-DC and DC-DC converters are renewed every 5 years, although the schedule can be postponed if the unit is fitted on a printed circuit card.",
    20, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Terminal Board",
    "Tighten screws",
    "0.5 year: tighten screws",
    "Terminal board screws are checked and tightened every 6 months to prevent loose connections.",
    20, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Proximity Switch",
    "Clean sensor head; check and adjust the clearance",
    "0.5 year: clean sensor head, check and adjust the clearance",
    "Proximity switch sensor heads are cleaned every 6 months, with the sensing clearance checked and adjusted at the same interval.",
    20, SRC)

add(VESSEL, RC_REF, DIV, RC_MTYPE, RC_MODEL, "", "Inverter",
    "Renew every 5 years",
    "5 years: renew",
    "Inverters in the remote control electric system are renewed on a 5-year cycle.",
    20, SRC)

header = ["Vessel","Manual Ref","Division","Machinery Type","Make and Model","Component Code","Component","Maintenance Job","Interval","Description","Manual Page","Source File"]

with open("/home/claude/evangelos_me_finished_plans/extracted_rows.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerow(header)
    w.writerows(rows)

print("rows written:", len(rows))
