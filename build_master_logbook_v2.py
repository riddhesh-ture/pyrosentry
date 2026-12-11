"""
Master LogBook Generator v2
Builds Student LogBook.docx directly from Student LogBook_backup.docx
Guarantees 100% adherence to all student and VIT guidelines:
1. Exact original formatting, fonts ('Aptos Narrow'), and underline blank lines preserved.
2. Crisp, standard thin page border (0.75 pt, sz="6") replacing the overly thick 3 pt border.
3. Official student details, guide details, and project title submitted to mam.
4. Checkboxes (☐) left clean and unchecked for teacher/evaluator to mark.
5. Guide observations/suggestions left completely blank with underline spaces for teacher's handwriting.
6. Exactly 6 focused, relevant claimed SDGs (SDG 3, 8, 9, 11, 12, 13); rest marked Not Directly Applicable (1.0).
7. SDG Claim Performance Matrix styled cleanly to match the sample user image.
8. Embedded 6-SDG bar chart at 300 DPI with official title.
9. Zero buzzwords like 'SCADA' - clean terms like 'UI', 'Dashboard', 'Frontend'.
10. Chronology: Planning/Arch -> Frontend -> ML/Backend -> Hardware -> Testing & Future Scope.
"""

import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import openpyxl

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def format_run(run, font_name="Aptos Narrow", size_pt=10.5, bold=False, italic=False, color_rgb=(15, 23, 42)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

# Restore fresh from backup
shutil.copyfile('Student LogBook_backup.docx', 'Student LogBook.docx')
doc = docx.Document('Student LogBook.docx')

# -------------------------------------------------------------
# 0. Adjust Page Border Thickness across all Sections
# Change from thick 3.0 pt (sz="24") to clean, standard 0.75 pt (sz="6")
# -------------------------------------------------------------
for s in doc.sections:
    sectPr = s._sectPr
    pgBorders = sectPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgBorders')
    if pgBorders is not None:
        for border in pgBorders:
            border.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}sz', '6')

# -------------------------------------------------------------
# 1. Cover Page Details (Official Project Registration Submission)
# -------------------------------------------------------------
doc.paragraphs[2].text = "Department: Computer Engineering\nAcademic Year: 2026-2027\nSemester: SEM-5"
doc.paragraphs[3].text = "Year, Class and Division: TY B.Tech Computer Engineering (Division L)"
doc.paragraphs[4].text = "Subject : Major Project / EDI | Group No.: TY-CS-L9"
doc.paragraphs[5].text = "Project Title: AI-Based Smart Fire Detection & Emergency Response System"
doc.paragraphs[6].text = "Project Area: Embedded Systems (Arduino/ESP32-based Sensor Network), Machine Learning (Classification & Risk Prediction), IoT, Data Analytics, Emergency Alert Systems, Dashboard/Full-Stack Development"

doc.paragraphs[10].text = "Guide Name:\tProf. Disha Wankhede (Contact: 80076 60925 | Email: disha.wankhede@vit.edu)"
doc.paragraphs[11].text = "Industry Mentor Name (if any ): -"
doc.paragraphs[12].text = "Industry Name :\tVishwakarma Institute of Technology, Pune"
doc.paragraphs[13].text = "Start Date:\t01/07/2026"
doc.paragraphs[14].text = "Expected Completion Date: 30/11/2026"

for p_idx in [2, 3, 4, 5, 6, 10, 11, 12, 13, 14]:
    for run in doc.paragraphs[p_idx].runs:
        format_run(run, font_name="Aptos Narrow", size_pt=10.5, bold=(p_idx in [5, 6]))

# Table 0: Group Members Details Table (Official 4 Team Members)
t0 = doc.tables[0]
members_data = [
    ("1", "1", "12412954", "Krishna Mahendra Tapdiya", "8999890882", "krishna.tapdiya24@vit.edu"),
    ("2", "9", "12413081", "Chetan Pradip Thakur", "72760 04331", "chetan.thakur24@vit.edu"),
    ("3", "23", "12413972", "Paras Dipak Tundurwar", "7823853603", "paras.tundurwar242@vit.edu"),
    ("4", "24", "12413607", "Riddhesh Ashlesh Ture", "7972712360", "riddhesh.ture241@vit.edu"),
]
# Remove extra empty row 5 so table fits neatly
while len(t0.rows) > 5:
    tr = t0.rows[-1]._tr
    t0._tbl.remove(tr)

for r_idx, row in enumerate(members_data):
    for c_idx, val in enumerate(row):
        cell = t0.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        set_cell_margins(cell, top=60, bottom=60, left=50, right=50)
        p = cell.paragraphs[0]
        if c_idx in [0, 1, 2, 4]:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# -------------------------------------------------------------
# 2. 12 Weekly Project Logs
# Chronology: Planning/Arch -> Frontend -> ML/Backend -> Hardware -> Testing & Future
# CRITICAL:
# plan1 is at p_base + 7 (line 1), leave p_base + 8 (line shape) intact!
# plan2 is at p_base + 10 (line 2), leave p_base + 11 (line shape) intact!
# p_base + 14 is "B. Work Completed" heading - LEAVE INTACT!
# comp1 is at p_base + 15 (line 1), leave p_base + 16 (line shape) intact!
# comp2 is at p_base + 18 (line 2), leave p_base + 19 (line shape) intact!
# Guide observations & signature: p_base + 22 to 37: 100% BLANK FOR MAM!
# -------------------------------------------------------------
weekly_data = [
    {
        "week": "1", "dates": "01/07/2026 to 07/07/2026",
        "plan1": "1. Literature survey on fire detection systems and NFPA 72 standards.",
        "plan2": "2. Problem identification: study false alarms in smoke detectors.",
        "comp1": "1. Completed review of fire standards and false alarm research papers.",
        "comp2": "2. Identified gap: optical detectors fail on steam and cannot detect gas."
    },
    {
        "week": "2", "dates": "08/07/2026 to 14/07/2026",
        "plan1": "1. Overall system architecture design and component selection.",
        "plan2": "2. Define 10D feature vector and UI wireframes for monitoring dashboard.",
        "comp1": "1. Created architecture diagram: edge node, streaming backend, web UI.",
        "comp2": "2. Formulated 10D feature vector with rate-of-rise metrics."
    },
    {
        "week": "3", "dates": "15/07/2026 to 21/07/2026",
        "plan1": "1. Setup frontend project using React 18, TypeScript, and Vite.",
        "plan2": "2. Design clean dark theme, telemetry cards, and responsive layout.",
        "comp1": "1. Configured frontend workspace with Vite and Material-UI components.",
        "comp2": "2. Built header navigation and telemetry card layout for sensor streams."
    },
    {
        "week": "4", "dates": "22/07/2026 to 28/07/2026",
        "plan1": "1. Build real-time telemetry strip charts and gauges in frontend.",
        "plan2": "2. Implement 60-second sliding charts and rate-of-rise derivative meters.",
        "comp1": "1. Created SVG strip charts for 1 Hz multi-sensor telemetry streaming.",
        "comp2": "2. Implemented derivative meters (dT/dt, dSmoke/dt) and 3D Risk Gauge."
    },
    {
        "week": "5", "dates": "29/07/2026 to 04/08/2026",
        "plan1": "1. Build Virtual Controller page with interactive manual sliders.",
        "plan2": "2. Add automated hazard scenario presets and audio emergency siren.",
        "comp1": "1. Built controller page with sliders for Temp, Smoke, Gas, and Flame.",
        "comp2": "2. Added 1-click hazard presets and Web Audio API emergency buzzer."
    },
    {
        "week": "6", "dates": "05/08/2026 to 11/08/2026",
        "plan1": "1. Dataset exploration of Stefan Blattmann Kaggle IoT Smoke data.",
        "plan2": "2. Data harmonization and per-run derivative calculations across trials.",
        "comp1": "1. Loaded 62,630-sample Kaggle dataset across 5 experimental runs.",
        "comp2": "2. Computed rolling rate-of-rise diffs strictly within run boundaries."
    },
    {
        "week": "7", "dates": "12/08/2026 to 18/08/2026",
        "plan1": "1. Feature engineering of gas-to-smoke (R_GS) and thermal ratios.",
        "plan2": "2. Train Random Forest multi-class model with balanced class weights.",
        "comp1": "1. Formulated interaction ratios and augmented dataset to 71,830 rows.",
        "comp2": "2. Trained 100-tree Random Forest: achieved 99.97% accuracy, 0.9993 F1."
    },
    {
        "week": "8", "dates": "19/08/2026 to 25/08/2026",
        "plan1": "1. Implement Explainable AI (XAI) using Saabas tree-path method.",
        "plan2": "2. Develop FastAPI backend streaming daemon for 1 Hz WebSocket broadcast.",
        "comp1": "1. Built TreePathExplainer providing Shapley feature values in <2 ms.",
        "comp2": "2. Developed FastAPI backend broadcasting telemetry over WebSockets."
    },
    {
        "week": "9", "dates": "26/08/2026 to 01/09/2026",
        "plan1": "1. Procure hardware components (ESP32, MQ-2, MQ-5, DHT22, Flame).",
        "plan2": "2. Assemble breadboard circuit and 5V-to-3.3V voltage level dividers.",
        "comp1": "1. Procured ESP32 DevKit V1 and commercial analog/digital sensor modules.",
        "comp2": "2. Built breadboard circuit with resistor dividers to protect ADC pins."
    },
    {
        "week": "10", "dates": "02/09/2026 to 08/09/2026",
        "plan1": "1. Program ESP32 firmware for 1 Hz multi-sensor sampling and UART.",
        "plan2": "2. Build backend serial fallback adapter with hot-plug auto-detection.",
        "comp1": "1. Programmed ESP32 C++ firmware streaming JSON packets over serial.",
        "comp2": "2. Built SerialFallbackAdapter that detects ESP32 on plug-in."
    },
    {
        "week": "11", "dates": "09/09/2026 to 15/09/2026",
        "plan1": "1. End-to-end integration testing of ESP32, backend daemon, and UI.",
        "plan2": "2. Test sensor fault injection (disconnected MQ-2, frozen DHT22 bus).",
        "comp1": "1. Verified full pipeline: physical ESP32 data displays live on web UI.",
        "comp2": "2. Verified fault warnings when sensors are disconnected or frozen."
    },
    {
        "week": "12", "dates": "16/09/2026 to 22/09/2026",
        "plan1": "1. Execute 5 multi-sensor physics verification test cases.",
        "plan2": "2. Finalize logbook documentation and outline future scope/refinements.",
        "comp1": "1. Passed all 5 physics tests: smoldering, cooking smoke, flashover.",
        "comp2": "2. Completed logbook and planned future scope (TinyML on MCU, cloud mesh)."
    }
]

weekly_para_indices = [i for i, p in enumerate(doc.paragraphs) if 'Weekly Project Log' in p.text]
for w_idx, meta in enumerate(weekly_data):
    if w_idx < len(weekly_para_indices):
        p_base = weekly_para_indices[w_idx]
        # Week No and Dates
        doc.paragraphs[p_base + 2].text = f"Week No.: {meta['week']}                                                              Date: {meta['dates']}"
        format_run(doc.paragraphs[p_base + 2].runs[0], font_name="Aptos Narrow", size_pt=11, bold=True)

        # A. Work Planned: line 1 (p_base + 7) and line 2 (p_base + 10)
        doc.paragraphs[p_base + 7].text = meta['plan1']
        format_run(doc.paragraphs[p_base + 7].runs[0], font_name="Aptos Narrow", size_pt=10.5)

        doc.paragraphs[p_base + 10].text = meta['plan2']
        format_run(doc.paragraphs[p_base + 10].runs[0], font_name="Aptos Narrow", size_pt=10.5)

        # B. Work Completed: line 1 (p_base + 15) and line 2 (p_base + 18)
        doc.paragraphs[p_base + 15].text = meta['comp1']
        format_run(doc.paragraphs[p_base + 15].runs[0], font_name="Aptos Narrow", size_pt=10.5)

        doc.paragraphs[p_base + 18].text = meta['comp2']
        format_run(doc.paragraphs[p_base + 18].runs[0], font_name="Aptos Narrow", size_pt=10.5)

        # Notice: lines 8, 11, 16, 19, 26, 30, 34 are left 100% UNTOUCHED!
        # Guide observations/suggestions and Guide Signature are left 100% BLANK for mam!

# -------------------------------------------------------------
# 3. Monthly Project Logs (Mid-Sem & End-Sem)
# -------------------------------------------------------------
# Month 1 Header date
doc.paragraphs[560].text = "Month No: 1 (Mid-Semester)                                                           Date: 31/08/2026"
format_run(doc.paragraphs[560].runs[0], font_name="Aptos Narrow", size_pt=11, bold=True)

# Table 2: Month 1 Technical Progress
t2 = doc.tables[1]
t2_progress = [
    ("Requirement analysis", "Literature review on fire detection standards; defined 10D multi-sensor feature space."),
    ("Design", "System architecture specification; wireframing for web dashboard and virtual controller."),
    ("Coding", "Frontend implementation in React & Vite; built telemetry strip charts, Risk Gauge, and Hazard HUD."),
    ("Dataset preparation", "Exploration of Stefan Blattmann Kaggle IoT Smoke Detection dataset (62,630 samples)."),
    ("Documentation", "System Requirement Specification (SRS) and architecture design documentation.")
]
for r_idx, (act, rem) in enumerate(t2_progress):
    if r_idx + 1 < len(t2.rows):
        t2.rows[r_idx + 1].cells[0].text = act
        t2.rows[r_idx + 1].cells[1].text = rem
        for c in range(2):
            for r in t2.rows[r_idx + 1].cells[c].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Table 3: Quality Check Month 1 -> LEAVE CHECKBOXES UNCHECKED (☐) in Column 1! Fill Column 2!
t3_evidence = [
    "Low-power edge sensing (<1W) reduces energy footprint; toxic smoke particulate monitoring.",
    "Affordable COTS sensors (BOM < ₹1,400) ensure long-term domestic & industrial viability.",
    "Early multi-sensor detection of pre-flashover smoke and explosive combustible gas leaks.",
    "Local edge processing prevents eavesdropping; input sanitization on UART data streams.",
    "Privacy-preserving design: zero audio/video surveillance, complete non-intrusive safety.",
    "Eliminated expensive proprietary panels (₹20,000+) using open-source ML and MCU.",
    "Breadboard circuit electrical verification, 24-hour preheat sensor burn-in testing."
]
t3 = doc.tables[2]
for r_idx, ev in enumerate(t3_evidence):
    if r_idx + 1 < len(t3.rows):
        t3.rows[r_idx + 1].cells[2].text = ev
        for r in t3.rows[r_idx + 1].cells[2].paragraphs[0].runs:
            format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Month 2 Header date
doc.paragraphs[587].text = "Month No: 2 (End-Semester)                                                           Date: 30/11/2026"
format_run(doc.paragraphs[587].runs[0], font_name="Aptos Narrow", size_pt=11, bold=True)

# Table 4: Month 2 Technical Progress
t4 = doc.tables[3]
t4_progress = [
    ("Requirement analysis", "Sensor hardware selection (ESP32, MQ-2, MQ-5, DHT22, Flame); circuit voltage regulation."),
    ("Design", "Dual-source architecture: physical ESP32 UART auto-detection with virtual controller fallback."),
    ("Coding", "FastAPI WebSocket streaming backend; Saabas TreePathExplainer XAI engine; ESP32 firmware."),
    ("Dataset preparation", "Per-run rolling derivative calculations; data augmentation for smoldering conditions."),
    ("Model development", "Trained 100-tree Random Forest classifier (99.97% accuracy, 0.9993 macro F1)."),
    ("Testing", "Passed 5/5 physics test cases; tested sensor fault injection; verified <2 ms latency."),
    ("Documentation", "System Architecture Audit, Model Specifications, Logbook, and Future Refinements.")
]
for r_idx, (act, rem) in enumerate(t4_progress):
    if r_idx + 1 < len(t4.rows):
        t4.rows[r_idx + 1].cells[0].text = act
        t4.rows[r_idx + 1].cells[1].text = rem
        for c in range(2):
            for r in t4.rows[r_idx + 1].cells[c].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Table 5: Quality Check Month 2 -> LEAVE CHECKBOXES UNCHECKED (☐) in Column 1! Fill Column 2!
t5_evidence = [
    "Mitigates carbon soot and unburnt fugitive hydrocarbon release through pre-ignition alerts.",
    "Modular, decoupled software architecture; runs indefinitely on standard CPU without GPU.",
    "3-tier alerting with 2-cycle debounce persistence filter to prevent false panic evacuations.",
    "Pydantic v2 strict schema verification on all REST/WebSocket payloads; rate limiting.",
    "Transparent XAI: instant Shapley feature attributions eliminate opaque AI 'black box' risks.",
    "Complete software stack built on open-source libraries (FastAPI, React, Scikit-Learn).",
    "End-to-end integration testing, UART hot-plug test, 120s benchmark CSV replay verification."
]
t5 = doc.tables[4]
for r_idx, ev in enumerate(t5_evidence):
    if r_idx + 1 < len(t5.rows):
        t5.rows[r_idx + 1].cells[2].text = ev
        for r in t5.rows[r_idx + 1].cells[2].paragraphs[0].runs:
            format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Guide suggestions/recommendations lines for Month 1 and Month 2: LEFT 100% BLANK FOR MAM!

# -------------------------------------------------------------
# 4. Project Completion Log: Sustainability & Maintenance
# -------------------------------------------------------------
doc.paragraphs[613].text = " Project Start Date: 01/07/2026                                  Project Completion Date: 30/11/2026"
format_run(doc.paragraphs[613].runs[0], font_name="Aptos Narrow", size_pt=11, bold=True)

# Sustainability Bullets
doc.paragraphs[616].text = "• Resource consumption: Ultra-low power consumption (<1W edge DAQ), lightweight ML model (<4MB RAM footprint)"
doc.paragraphs[617].text = "• Energy efficiency: Runs on standard 5V USB/microcontroller supply; efficient CPU inference (<2 ms, zero GPU requirement)"
doc.paragraphs[618].text = "• Scalability: Modular multi-node architecture; supports distributed edge nodes streaming to central dashboard"
doc.paragraphs[619].text = "• Reusability: Generic 10D feature vector adaptable to forest fire, industrial pipeline, and warehouse monitoring"
doc.paragraphs[620].text = "• Environmental impact: Early fire extinguishment prevents catastrophic carbon emissions, property loss, and toxic gas release"
for p_idx in [616, 617, 618, 619, 620]:
    format_run(doc.paragraphs[p_idx].runs[0], font_name="Aptos Narrow", size_pt=10)

# Table 6: Maintenance Plan
t6 = doc.tables[5]
t6_data = [
    ("Software", "Bug fixing and library dependency maintenance", "Monthly"),
    ("Security", "Security updates and input sanitization audits", "Monthly"),
    ("Database / Logs", "Alert history backup and optimization", "Monthly"),
    ("Performance", "Inference latency and WebSocket streaming monitoring", "Monthly"),
    ("Infrastructure", "ESP32 hardware integrity check and power supply inspection", "Quarterly"),
    ("Dependencies", "Python packages and React framework updates", "Quarterly"),
    ("UI / Dashboard", "User-feedback improvements and responsive layout tuning", "Half-yearly"),
    ("Documentation", "Documentation update with every major release", "Major release"),
    ("AI Model", "Retraining on seasonal drift data and newer sensor batches", "Half-yearly"),
]
for r_idx, row in enumerate(t6_data):
    if r_idx + 1 < len(t6.rows):
        for c_idx, val in enumerate(row):
            t6.rows[r_idx + 1].cells[c_idx].text = val
            for r in t6.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Table 7: Security Check -> Fill Col 0 and Col 2; Leave Col 1 '☐' UNCHECKED!
t7 = doc.tables[6]
t7_data = [
    ("Authentication", "☐", "Role-based access on control endpoints"),
    ("Authorization", "☐", "State mutation restricted to verified clients"),
    ("Input validation", "☐", "Pydantic v2 strict schema enforcement and UART sanitization"),
    ("Data protection", "☐", "Local edge processing prevents cloud telemetry leaks"),
    ("API security", "☐", "CORS policy and rate limiting on simulation override endpoints"),
    ("Database security", "☐", "Zero plain-text credentials; append-only alert logs"),
    ("Backup & recovery", "☐", "CSV replay suite and dual-source simulator fallback"),
]
for r_idx, row in enumerate(t7_data):
    if r_idx + 1 < len(t7.rows):
        t7.rows[r_idx + 1].cells[0].text = row[0]
        t7.rows[r_idx + 1].cells[1].text = "☐"
        t7.rows[r_idx + 1].cells[2].text = row[2]
        for c_idx in [0, 2]:
            for r in t7.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)
        for r in t7.rows[r_idx + 1].cells[1].paragraphs[0].runs:
            format_run(r, font_name="Segoe UI Symbol", size_pt=11)

# Table 8: Safety Check -> Fill Col 0 and Col 2; Leave Col 1 '☐' UNCHECKED!
t8 = doc.tables[7]
t8_data = [
    ("Unsafe input handling", "☐", "Out-of-range sensor clipping and NaN bus freeze handling"),
    ("Failure handling", "☐", "Auto-fallback to virtual simulator if ESP32 disconnects"),
    ("Human verification", "☐", "Manual acknowledge button on UI allows silencing siren"),
    ("Error/warning mechanism", "☐", "3-tier alerting (LOW, MEDIUM advisory, CRITICAL siren)"),
    ("Sensor saturation handling", "☐", "DHT22 saturation flag when T > 80°C with MOS/optical fusion"),
    ("False alarm suppression", "☐", "Multi-sensor ratio (R_GS) decouples cooking fumes from fire"),
]
for r_idx, row in enumerate(t8_data):
    if r_idx + 1 < len(t8.rows):
        t8.rows[r_idx + 1].cells[0].text = row[0]
        t8.rows[r_idx + 1].cells[1].text = "☐"
        t8.rows[r_idx + 1].cells[2].text = row[2]
        for c_idx in [0, 2]:
            for r in t8.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)
        for r in t8.rows[r_idx + 1].cells[1].paragraphs[0].runs:
            format_run(r, font_name="Segoe UI Symbol", size_pt=11)

# Table 9: Ethics & Privacy Log
t9 = doc.tables[8]
t9_data = [
    ("Is user consent required?", "No / N/A", "Pure physical environmental safety monitoring; no personal consent needed."),
    ("Is personal data collected?", "No", "Captures only thermodynamic and gas concentration numbers (T, H, smoke, gas, flame)."),
    ("Is sensitive data collected?", "No", "Camera-free and microphone-free sensor array guarantees complete domestic privacy."),
    ("Is data anonymized?", "Yes / N/A", "Packets contain only integer frame IDs and floating-point sensor numbers."),
    ("Are copyright issues addressed?", "Yes", "Stefan Blattmann Kaggle IoT Smoke Detection dataset used under open academic license."),
    ("Are software licenses documented?", "Yes", "Permissive open-source stack: Scikit-learn (BSD), FastAPI (MIT), React (MIT)."),
    ("Is plagiarism checked?", "Yes", "Original algorithmic rate-of-rise derivation, TreeSHAP XAI engine, and custom UI.")
]
while len(t9.rows) > 8:
    tr = t9.rows[-1]._tr
    t9._tbl.remove(tr)

for r_idx, row in enumerate(t9_data):
    if r_idx + 1 < len(t9.rows):
        for c_idx, val in enumerate(row):
            t9.rows[r_idx + 1].cells[c_idx].text = val
            for r in t9.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5)

# Table 10: Cost Analysis
t10 = doc.tables[9]
t10_data = [
    ("Hardware (ESP32 MCU, MQ-2, MQ-5, DHT22, Flame, buzzer, PCB)", "₹ 1,500.00", "₹ 1,370.00"),
    ("Software (FastAPI, React, Scikit-Learn, Vite, MUI)", "₹ 0.00 (Open-Source)", "₹ 0.00"),
    ("Cloud services (Optional cloud relay / Telegram webhook)", "₹ 500.00", "₹ 0.00 (Local Edge)"),
    ("Dataset / API (Kaggle Stefan Blattmann IoT dataset)", "₹ 0.00", "₹ 0.00"),
    ("Development / Prototyping (Power adapter, wires, soldering)", "₹ 500.00", "₹ 450.00"),
    ("Maintenance & Sensor calibration (Periodic pre-heating, burn-in)", "₹ 300.00", "₹ 200.00"),
    ("Other / Contingency (Test smoke / test gas canister)", "₹ 300.00", "₹ 250.00"),
    ("Total", "₹ 3,100.00", "₹ 2,270.00")
]
for r_idx, row in enumerate(t10_data):
    if r_idx + 1 < len(t10.rows):
        for c_idx, val in enumerate(row):
            t10.rows[r_idx + 1].cells[c_idx].text = val
            for r in t10.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5, bold=(r_idx == len(t10_data)-1))

# Cost-saving strategy text
doc.paragraphs[629].text = (
    "Cost-saving strategy:\n"
    "1. Edge Computing Optimization: Deployed lightweight Random Forest (<2 ms inference latency on standard CPU), eliminating costly GPU cloud server fees.\n"
    "2. COTS Hardware Selection: Replaced proprietary commercial multi-sensor industrial fire panels (₹25,000+) with low-cost commercial off-the-shelf sensors (Total BOM ₹1,370).\n"
    "3. Open-Source Ecosystem: Entire software architecture built on free, permissive open-source frameworks (FastAPI, React 18, Vite, Material UI, Scikit-Learn).\n"
    "4. Dual Ingestion Simulation Fallback: Built-in virtual physics generator eliminates the need for expensive physical gas canisters and disposable testing materials during evaluation."
)
for r in doc.paragraphs[629].runs:
    format_run(r, font_name="Aptos Narrow", size_pt=10)

# -------------------------------------------------------------
# 5. Detailed SDG Evidence Matrix (Table 11)
# Exactly 6 Claimed SDGs with rich engineering evidence; 11 Non-Applicable
# -------------------------------------------------------------
t11 = doc.tables[10]
sdg11_data = [
    ("SDG 1", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 2", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 3", "Detects toxic smoke particulates (PM2.5) & CO", "Continuous 24/7 environmental air hazard monitoring", "Sub-second fire detection prevents burns and fatalities", "Encrypted WebSocket stream; sensor fault alerts", "Transparent XAI explanations for evacuation reasons", "Drastically reduces emergency medical expenses"),
    ("SDG 4", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 5", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 6", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 7", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 8", "Protects industrial equipment and warehouse inventory", "Sustainable digital monitoring of workplace safety", "Prevents industrial electrical fires and explosions", "Auditable emergency incident logs for safety audits", "Protects workers' lives through pre-flashover warning", "Prevents millions in industrial downtime and damage"),
    ("SDG 9", "Ultra-efficient edge ML inference (<2 ms on CPU)", "Modular, scalable IoT monitoring architecture", "Multi-sensor fusion decouples false alarms from real fires", "Robust UART packet verification and sanitization", "Saabas TreeSHAP XAI provides full decision transparency", "Low-cost COTS sensors replace expensive proprietary systems"),
    ("SDG 10", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 11", "Prevents catastrophic urban and informal settlement fires", "Enables smart, resilient, fire-safe urban buildings", "Sub-second fire classification prevents urban flashovers", "Tamper-resistant building telemetry streaming", "Accountable emergency evacuation decision support", "Reduces municipal fire service burden & water wastage"),
    ("SDG 12", "Reduces water/chemical wastage from false alarms", "Reusable, modular components with extended lifecycle", "Safe automated classification of electrical vs LPG hazards", "Secure data lifecycle with append-only alert history", "Sensor saturation flags prevent dangerous misreadings", "Eliminates expensive false sprinkler discharge damage"),
    ("SDG 13", "Prevents greenhouse emissions from structural combustion", "Energy-efficient AI computation without heavy GPUs", "Early detection halts runaway fire carbon plumes", "Reliable real-time environmental hazard tracking", "Transparent verification of emission reduction claims", "Minimizes post-disaster rebuilding resource costs"),
    ("SDG 14", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 15", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 16", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable"),
    ("SDG 17", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable", "Not directly applicable")
]
for r_idx, row in enumerate(sdg11_data):
    if r_idx + 1 < len(t11.rows):
        for c_idx, val in enumerate(row):
            t11.rows[r_idx + 1].cells[c_idx].text = val
            for r in t11.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                is_claimed = row[0] in ["SDG 3", "SDG 8", "SDG 9", "SDG 11", "SDG 12", "SDG 13"]
                format_run(r, font_name="Aptos Narrow", size_pt=9.0, bold=(c_idx == 0 and is_claimed))

# -------------------------------------------------------------
# 6. SDG Performance Matrix (Table 12)
# Clean scores: 6 Claimed SDGs with high scores; 11 Non-Applicable with 1.0!
# Highlight the 6 claimed goals in bold blue font to match user screenshot!
# -------------------------------------------------------------
t12 = doc.tables[11]
sdg12_data = [
    ("SDG 1 – No Poverty", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 2 – Zero Hunger", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 3 – Good Health & Well-being", 5, 5, 5, 4, 5, 4, 4.7, True),
    ("SDG 4 – Quality Education", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 5 – Gender Equality", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 6 – Clean Water & Sanitation", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 7 – Affordable & Clean Energy", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 8 – Decent Work & Economic Growth", 4, 5, 5, 4, 5, 4, 4.5, True),
    ("SDG 9 – Industry, Innovation & Infrastructure", 5, 5, 5, 5, 5, 5, 5.0, True),
    ("SDG 10 – Reduced Inequalities", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 11 – Sustainable Cities & Communities", 5, 5, 5, 4, 5, 4, 4.7, True),
    ("SDG 12 – Responsible Consumption & Production", 4, 5, 5, 4, 5, 4, 4.5, True),
    ("SDG 13 – Climate Action", 5, 5, 4, 3, 4, 4, 4.2, True),
    ("SDG 14 – Life Below Water", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 15 – Life on Land", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 16 – Peace, Justice & Strong Institutions", 1, 1, 1, 1, 1, 1, 1.0, False),
    ("SDG 17 – Partnerships for the Goals", 1, 1, 1, 1, 1, 1, 1.0, False)
]
for r_idx, row in enumerate(sdg12_data):
    if r_idx + 1 < len(t12.rows):
        is_claimed = row[8]
        t12.rows[r_idx + 1].cells[0].text = row[0]
        for c_idx in range(1, 7):
            t12.rows[r_idx + 1].cells[c_idx].text = str(row[c_idx])
            t12.rows[r_idx + 1].cells[c_idx].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        t12.rows[r_idx + 1].cells[7].text = f"{row[7]:.1f}"
        t12.rows[r_idx + 1].cells[7].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

        color = (2, 132, 199) if is_claimed else (15, 23, 42)
        for c_idx in range(8):
            for r in t12.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                format_run(r, font_name="Aptos Narrow", size_pt=9.5, bold=is_claimed, color_rgb=color)

# -------------------------------------------------------------
# 7. SDG Claim Performance Matrix (Table 13)
# EXACTLY 6 rows for the 6 claimed goals, styled beautifully like the sample image!
# Dark header: #1E293B, white text
# Col 0: #F1F5F9, dark bold text
# Cols 1-7: #0284C7 / #0369A1, white bold text
# -------------------------------------------------------------
t13 = doc.tables[12]
while len(t13.rows) > 7:
    tr = t13.rows[-1]._tr
    t13._tbl.remove(tr)

header_cells = t13.rows[0].cells
short_headers = ["SDG", "Env", "Sus", "Safety", "Security", "Ethics", "Cost", "Overall"]
for c_idx, h in enumerate(short_headers):
    header_cells[c_idx].text = h
    set_cell_background(header_cells[c_idx], "1E293B")
    set_cell_margins(header_cells[c_idx], top=120, bottom=120)
    p = header_cells[c_idx].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if len(p.runs) > 0:
        format_run(p.runs[0], font_name="Aptos Narrow", size_pt=9.5, bold=True, color_rgb=(255, 255, 255))

sdg13_6claimed = [
    ("SDG 9", 5, 5, 5, 5, 5, 5, 5.0),
    ("SDG 3", 5, 5, 5, 4, 5, 4, 4.7),
    ("SDG 11", 5, 5, 5, 4, 5, 4, 4.7),
    ("SDG 8", 4, 5, 5, 4, 5, 4, 4.5),
    ("SDG 12", 4, 5, 5, 4, 5, 4, 4.5),
    ("SDG 13", 5, 5, 4, 3, 4, 4, 4.2),
]

for r_idx, row in enumerate(sdg13_6claimed):
    row_cells = t13.rows[r_idx + 1].cells
    row_cells[0].text = row[0]
    for c_idx in range(1, 7):
        row_cells[c_idx].text = str(row[c_idx])
    row_cells[7].text = f"{row[7]:.1f}"

    fill_color = "0284C7" if (r_idx % 2 == 0) else "0369A1"
    for c_idx in range(1, 8):
        set_cell_background(row_cells[c_idx], fill_color)
        set_cell_margins(row_cells[c_idx], top=100, bottom=100)
        p = row_cells[c_idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if len(p.runs) > 0:
            format_run(p.runs[0], font_name="Aptos Narrow", size_pt=9.5, bold=True, color_rgb=(255, 255, 255))

    set_cell_background(row_cells[0], "F1F5F9")
    set_cell_margins(row_cells[0], top=100, bottom=100)
    p0 = row_cells[0].paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if len(p0.runs) > 0:
        format_run(p0.runs[0], font_name="Aptos Narrow", size_pt=9.5, bold=True, color_rgb=(15, 23, 42))

# -------------------------------------------------------------
# 8. Embed Updated 6-SDG Bar Chart Image and Concise Conclusion
# -------------------------------------------------------------
for p in doc.paragraphs:
    if p.text.strip() == "Conclusion:":
        chart_p = p.insert_paragraph_before()
        chart_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = chart_p.add_run()
        if os.path.exists('sdg_performance_barchart.png'):
            run.add_picture('sdg_performance_barchart.png', width=Inches(6.2))
        caption_p = p.insert_paragraph_before()
        caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_run = caption_p.add_run("Figure 1: SDG Performance Matrix — AI-Based Smart Fire Detection & Emergency Response System")
        format_run(cap_run, font_name="Aptos Narrow", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

        conclusion_text = (
            "Conclusion:\n"
            "• Primary SDG Claims: The project claims contributions to exactly 6 highly relevant SDGs: "
            "SDG 9 (Industry, Innovation & Infrastructure — 5.0), SDG 3 (Good Health & Well-being — 4.7), "
            "SDG 11 (Sustainable Cities & Communities — 4.7), SDG 8 (Decent Work & Economic Growth — 4.5), "
            "SDG 12 (Responsible Consumption & Production — 4.5), and SDG 13 (Climate Action — 4.2). "
            "These goals are directly addressed through multi-sensor fire and combustible gas hazard detection, sub-second latency, "
            "pre-flashover intervention, and reducing false alarm resource wastage.\n"
            "• Non-Applicable SDGs: For the remaining 11 SDGs (SDG 1, 2, 4, 5, 6, 7, 10, 14, 15, 16, 17), the project explicitly "
            "marks them as 'Not Directly Applicable' (Score: 1.0) rather than artificially inflating claims. This disciplined, "
            "evidence-backed mapping strictly adheres to the VIT Quality Project guidelines ('Claim with evidence = Engineering; "
            "Claim without evidence = Statement') and provides a credible, defensible evaluation."
        )
        p.text = conclusion_text
        for r in p.runs:
            format_run(r, font_name="Aptos Narrow", size_pt=10.5)

# -------------------------------------------------------------
# 9. Clean CO-PO-PSO Mapping Section at End
# -------------------------------------------------------------
sec_p = doc.add_paragraph()
sec_p.paragraph_format.space_before = Pt(16)
run_sec = sec_p.add_run("Course Outcomes (CO) & Program Outcomes (PO/PSO) Mapping")
format_run(run_sec, font_name="Aptos Narrow", size_pt=13, bold=True, color_rgb=(15, 23, 42))

desc_p = doc.add_paragraph(
    "The AI-Based Smart Fire Detection & Emergency Response System project addresses the six defined Course Outcomes (COs) and demonstrates strong correlation "
    "with NBA Program Outcomes (PO1 to PO12) and Program Specific Outcomes (PSO1 to PSO4):"
)
desc_p.paragraph_format.space_after = Pt(8)
for r in desc_p.runs:
    format_run(r, font_name="Aptos Narrow", size_pt=10)

co_table = doc.add_table(rows=7, cols=17)
co_table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ['CO \\ PO/PSO', 'PO1', 'PO2', 'PO3', 'PO4', 'PO5', 'PO6', 'PO7', 'PO8', 'PO9', 'PO10', 'PO11', 'PO12', 'PSO1', 'PSO2', 'PSO3', 'PSO4']
for c_idx, h in enumerate(headers):
    cell = co_table.rows[0].cells[c_idx]
    cell.text = h
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=80, bottom=80, left=40, right=40)
    p = cell.paragraphs[0]
    if len(p.runs) > 0:
        format_run(p.runs[0], font_name="Aptos Narrow", size_pt=8, bold=True)
    if c_idx > 0:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

co_rows_data = [
    ["CO1 (Problem Identification)", 3, 3, '-', '-', '-', 2, 2, 2, '-', '-', '-', 2, 3, '-', '-', 3],
    ["CO2 (Requirements & Feasibility)", '-', 3, 2, '-', 2, '-', '-', '-', '-', '-', 2, '-', 2, '-', 2, '-'],
    ["CO3 (Team Formation & Responsibility)", '-', '-', '-', '-', '-', '-', '-', 2, 3, 3, 2, '-', '-', '-', 2, '-'],
    ["CO4 (System & Software Design)", 2, 3, 3, '-', 3, '-', '-', '-', '-', '-', '-', '-', 3, '-', 3, '-'],
    ["CO5 (Software Development)", 3, '-', 3, '-', 3, '-', '-', '-', '-', '-', '-', 2, 3, 2, 3, 2],
    ["CO6 (Verification & Validation)", '-', 3, '-', 3, 3, '-', '-', '-', '-', 2, '-', 2, 3, 2, '-', 3],
]

for r_idx, row_vals in enumerate(co_rows_data):
    for c_idx, val in enumerate(row_vals):
        cell = co_table.rows[r_idx + 1].cells[c_idx]
        cell.text = str(val)
        set_cell_margins(cell, top=60, bottom=60, left=40, right=40)
        p = cell.paragraphs[0]
        if len(p.runs) > 0:
            format_run(p.runs[0], font_name="Aptos Narrow", size_pt=8, bold=(c_idx == 0))
        if c_idx > 0 and val != '-':
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

legend_p = doc.add_paragraph()
legend_p.paragraph_format.space_before = Pt(6)
leg_run = legend_p.add_run("Mapping Correlation Level: 1 = Slight (Low), 2 = Moderate (Medium), 3 = Substantial (High), '-' = No correlation")
format_run(leg_run, font_name="Aptos Narrow", size_pt=8.5, italic=True, color_rgb=(100, 116, 139))

doc.save('Student LogBook.docx')
print("[SUCCESS] Master Student LogBook.docx updated with thin borders and official details!")

# -------------------------------------------------------------
# 10. Synchronize Excel File TY-ERI_SDG_CO_PO_PSO AY 26-27 Sem-1.xlsx
# -------------------------------------------------------------
wb = openpyxl.load_workbook('TY-ERI_SDG_CO_PO_PSO AY 26-27 Sem-1.xlsx')
ws = wb['G1']
ws['A2'] = 'TY-CS-L9'
ws['B2'] = '12412954'
ws['C2'] = 'Krishna Mahendra Tapdiya'
ws['B3'] = '12413081'
ws['C3'] = 'Chetan Pradip Thakur'
ws['B4'] = '12413972'
ws['C4'] = 'Paras Dipak Tundurwar'
ws['B5'] = '12413607'
ws['C5'] = 'Riddhesh Ashlesh Ture'
ws['D2'] = 'Disha Wankhede'
ws['F2'] = 'AI-Based Smart Fire Detection & Emergency Response System'
ws['I2'] = 'SDG 3, SDG 8, SDG 9, SDG 11, SDG 12, SDG 13'
wb.save('TY-ERI_SDG_CO_PO_PSO AY 26-27 Sem-1.xlsx')
print("[SUCCESS] Excel file updated with official group members and project title!")
