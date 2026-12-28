# PMS Task List — BETTY / EVANGELOS / GEORGE

Consolidated Planned Maintenance System (PMS) task list spanning three vessels:
- **BETTY** — Hyundai Mipo Dockyard, main engine Hyundai-MAN B&W S46MC-C
- **EVANGELOS** — Oshima Shipbuilding (formerly "ATHENA"), main engine Kawasaki-MAN B&W 6S50MC-C7
- **GEORGE** — Shimanami Shipyard/Imabari Shipbuilding, main engine Mitsui MAN B&W S46MC-C

## Contents

- `deliverable/Betty_Evangelos_PMS_Task_List.xlsx` — the master workbook. Sheets:
  - `PMS Maintenance Schedule` — core 12-column task list (Vessel, Manual Ref, Division, Machinery Type, Make and Model, Component Code, Component, Maintenance Job, Interval, Description, Manual Page, Source File)
  - `PMS Gaps - For Review` / `PMS Gaps - Claude Review` — equipment/coverage gap analysis, with a Source column citing manufacturer/class/flag-state service bulletins where applicable
  - `Manual` — user-uploaded ground-truth reference sheet (literal job vocabulary from source manuals)
  - `Manual Claude` — full working sheet (14 columns incl. Sub Component, PDF Reference Title), with Maintenance Job reclassified to mirror `Manual`'s constrained vocabulary (Check Condition, Overhaul, Cleaning, Exchange, Adjustment to be carried out, Draining, Grease, Paint, Oil Renew, Check Oil, Manual movement, Cleaning and Lubricating, Hydrostatic Pressure)
  - `Service Letters - Claude` — manufacturer/class/flag-state service letter and bulletin catalog

- `work/` — scripts, extracted CSVs, and research/QA notes generated while building the workbook, organized by task (PDF extraction and merge scripts, QA/interval-fix scripts, job-reclassification scripts, service-letter research, etc.)

