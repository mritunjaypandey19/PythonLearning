from docx import Document

# Create document
doc = Document()

# Title
doc.add_heading('Automation Test Plan', level=1)

# Metadata
doc.add_paragraph("""
**Product:** AMS / SMS  
**Prepared by:** Aayra Kasera – QA Test Lead  
**Reviewers:** Hannah Hutton, Rob Glatzel  
**Approvers:** Rob Glatzel, Roberta Molson  
**Version:** Draft 1.0  
**Date:** 21 Oct 2025
""")

# Section 1: Objective
doc.add_heading('1. Objective', level=2)
doc.add_paragraph(
    "This Automation Test Plan defines the process, scope, tools, environments, and timelines for implementing and executing automated regression testing for AMS/SMS and its integrations. "
    "The goal is to ensure consistent, repeatable, and efficient regression coverage without impacting production release timelines."
)

# Section 2: Regression Process
doc.add_heading('2. Regression Testing Process', level=2)
doc.add_paragraph("1. Manual Testing – TEST Environment: Validate stability and functionality of the current release.")
doc.add_paragraph("2. Manual Testing – TRAINING Environment: Validate new or updated features of the current release.")
doc.add_paragraph("3. Automation Testing – TRAINING Environment: Automate and execute regression test cases for previously released functionalities.")

# Section 3: Scope and Priorities
doc.add_heading('3. Scope and Priorities', level=2)
table = doc.add_table(rows=1, cols=7)
hdr_cells = table.rows[0].cells
headers = ["Priority", "Platform / Integration", "Regression Scope", "Manual Test Cases",
           "Effort / Scenario", "Tentative Duration", "Environment"]
for i, header in enumerate(headers):
    hdr_cells[i].text = header

data = [
    ["P3", "AMS/SMS", "LAPs, Trips, Studies, Obligations, Approvals, Agreements, Disturbance Tracking, Contacts, Work Items, Hubs, Sites, Land Tenure",
     "LAPs – 4, Agreements – 5, Approvals – 5, Obligations – 2, Surveys – 3", "3 days/scenario", "19 Nov 2025 – 27 Feb 2026", "TEST, TRAINING"],
    ["P1", "AMS/SMS → AWS Fileshare → GIS", "Validate JSON flow to GIS", "TBD", "3 days/scenario", "TBD", "TEST, TRAINING"],
    ["P2", "AMS/SMS → Smartsheet", "Validate data flow to Smartsheet", "TBD", "After manual validation", "TBD", "TEST, TRAINING"],
    ["N/A", "AMS/SMS → SharePoint", "Verify document uploads", "Covered in P1", "N/A", "N/A", "TEST, TRAINING"],
    ["P4 (Future)", "TEMS", "No regression planned", "N/A", "N/A", "Future", "TEST, TRAINING"]
]
for row_data in data:
    row_cells = table.add_row().cells
    for i, val in enumerate(row_data):
        row_cells[i].text = val

# Save file
doc.save("Automation_Test_Plan_AyraKasera.docx")
print("✅ Word document 'C:\\\\Users\\\\Jay\\\\Documents\\\\STAS\\\\Automation_Test_Plan_AyraKasera.docx' has been created successfully.")
