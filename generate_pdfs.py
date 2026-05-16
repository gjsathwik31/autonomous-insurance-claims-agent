import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_pdf(filename, content):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica", 12)
    
    y = height - 50
    for line in content.split('\n'):
        c.drawString(50, y, line)
        y -= 20
    c.save()

# fnol4.pdf - Specialist Queue
content4 = """First Notice of Loss Report

Policy Number: POL-004
Policyholder Name: Dana Scully
Effective Dates: 2023-01-01 to 2024-01-01
Incident Date: 2023-10-31
Incident Time: 23:00 PM
Location: Medical Center
Description: Slipped on wet floor and broke an arm. Requires surgery.
Claimant: Dana Scully
Contact Details: dana@example.com
Asset Type: Personal Health
Asset ID: N/A
Estimated Damage: $15000.00
Claim Type: Injury
"""

# fnol5.pdf - Standard Processing
content5 = """First Notice of Loss Report

Policy Number: POL-005
Policyholder Name: Fox Mulder
Effective Dates: 2023-02-01 to 2024-02-01
Incident Date: 2023-11-15
Incident Time: 15:00 PM
Location: Highway 51
Description: Windshield cracked due to flying debris from a truck.
Claimant: Fox Mulder
Contact Details: fox@example.com
Asset Type: 2020 Ford Explorer
Asset ID: VIN-1122334455
Estimated Damage: $800.00
Claim Type: Auto
"""

os.makedirs("sample_documents", exist_ok=True)
create_pdf("sample_documents/fnol4.pdf", content4)
create_pdf("sample_documents/fnol5.pdf", content5)
print("PDFs generated successfully.")
