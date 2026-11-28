import openpyxl
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import qrcode
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("DejaVu", "fonts/DejaVuSans.ttf"))
pdf = canvas.Canvas("dokuments ar qr kodiem.pdf", pagesize=A4)

excel_fails = openpyxl.load_workbook("studentu saraksts.xlsx")
worksheet = excel_fails["saraksts"] 

for row_number in range(2, 12):
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)

    student_id = worksheet.cell(row=row_number, column=3).value
    qr.add_data(student_id)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    gatavs_qr_kods = f"qr_{student_id}.png"
    img.save(f"qr kodi (attēli)/{gatavs_qr_kods}")

    pdf.setFont("DejaVu", 18)
    pdf.drawCentredString(105 * mm, 275 * mm, "Ieskaites darbs")

    pdf.setFont("DejaVu", 10)
    pdf.drawString(20 * mm, 250 * mm, "Ieskaites darba uzdevums:")
    
    pdf.setFont("DejaVu", 10)
    pdf.drawString(20 * mm, 242 * mm, 'Uzrakstiet eseju par tēmu: "kāds temats"')

    pdf.drawImage(f"qr kodi (attēli)/{gatavs_qr_kods}", 160 * mm, 255 * mm, width=30 * mm, height=30 * mm)
    pdf.showPage()

pdf.save()