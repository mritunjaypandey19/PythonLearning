from docx import Document

# Create a blank Automation Test Plan template document
doc = Document()
doc.add_heading("Automation Test Plan", level=1)

sections = [
    ("1. Introduction", ["Purpose:", "Objectives:"]),
    ("2. Scope", ["In Scope:", "Out of Scope:"]),
    ("3. Automation Tool Selection", ["Selected Tools / Frameworks:", "Tool Evaluation Criteria:"]),
    ("4. Automation Framework Design", ["Framework Type:", "Framework Components:"]),
    ("5. Test Environment", ["Test Environments:", "Browsers / Devices:", "Test Data Management:"]),
    ("6. Test Case Selection Criteria", ["To Automate:", "Not to Automate:"]),
    ("7. Execution Strategy", ["Execution Frequency:", "Execution Method:", "Result Analysis and Reporting:"]),
    ("8. Roles and Responsibilities", []),
    ("9. Deliverables", []),
    ("10. Schedule and Milestones", []),
    ("11. Metrics and Reporting", ["Key Metrics:"]),
    ("12. Risk and Mitigation", []),
    ("13. Maintenance Plan", []),
    ("14. Approval", []),
]

for title, items in sections:
    doc.add_heading(title, level=2)
    for item in items:
        doc.add_paragraph(item, style='List Bullet')
        doc.add_paragraph("." * 80)

# Add tables for specific sections
doc.add_heading("Roles and Responsibilities", level=3)
table = doc.add_table(rows=2, cols=2)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Role'
hdr_cells[1].text = 'Responsibility'

doc.add_heading("Schedule and Milestones", level=3)
table = doc.add_table(rows=2, cols=4)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Phase'
hdr_cells[1].text = 'Start Date'
hdr_cells[2].text = 'End Date'
hdr_cells[3].text = 'Deliverable'

doc.add_heading("Risk and Mitigation", level=3)
table = doc.add_table(rows=2, cols=3)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Risk'
hdr_cells[1].text = 'Impact'
hdr_cells[2].text = 'Mitigation'

doc.add_heading("Approval", level=3)
table = doc.add_table(rows=2, cols=4)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Name'
hdr_cells[1].text = 'Role'
hdr_cells[2].text = 'Signature'
hdr_cells[3].text = 'Date'

# Save the document
doc.save("Automation_Test_Plan_Template.docx")
print("✅ File saved as 'Automation_Test_Plan_Template.docx'")