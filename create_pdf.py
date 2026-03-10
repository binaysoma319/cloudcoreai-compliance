from fpdf import FPDF
from fpdf.enums import XPos, YPos

pdf = FPDF()
pdf.add_page()
pdf.set_margins(15, 15, 15)

with open('data/sample_policies/test_company_policy.txt', 'r') as f:
    lines = f.readlines()

for line in lines:
    line = line.strip()
    line = line.encode('latin-1', 'replace').decode('latin-1')
    if line == '':
        pdf.ln(4)
    elif line.isupper() and line.endswith(':'):
        pdf.set_font('Helvetica', 'B', 13)
        pdf.ln(3)
        pdf.cell(0, 8, line,
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT)
    else:
        pdf.set_font('Helvetica', '', 11)
        pdf.cell(0, 7, line,
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT)

pdf.output('data/sample_policies/test_company_policy.pdf')
print('Test policy PDF created!')
