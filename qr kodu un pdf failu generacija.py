import openpyxl
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import qrcode
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("DejaVu", "fonts/DejaVuSans.ttf")) # Reģistrējot šo fontu, var izmantot latviešu valodas burtus pdf failā
pdf = canvas.Canvas("dokuments ar qr kodiem.pdf", pagesize=A4) # izveidojas pdf dokuments

excel_fails = openpyxl.load_workbook("studentu saraksts.xlsx") # python lasa excel failu
worksheet = excel_fails["saraksts"] # python lasa excel faila lapu, kur ir studentu vardu, uzvārdu un apliec. nr. saraksts

for row_number in range(2, worksheet.max_row + 1): # šis cikls izveido qr kodu ar katra sudenta aplicības numuru un novieto to uz lapas pdf failā. cikls iterējas līdz pēdejai rindai, kurā vēl ir uzrakstīti apliec. nr. (ieskaitot)
    qr = qrcode.QRCode(# izmantojot klasi QRCode no bibliotēkas qrcode ir vieglāk regulēt qr koda parametrus, piem, izmēru
    version=1, # ja version=1, tad qr kods ir 21x21 matrica 
    error_correction=qrcode.constants.ERROR_CORRECT_L, # Nosaka QR koda kļūdu labošanas līmeni: _L -> 7% no datiem var tikt atjaunoti
    box_size=10, #Katra kvadrāta izmērs piksēļos
    border=4) #QR koda apkārtējās apmales biezums

    student_id = worksheet.cell(row=row_number, column=3).value #studenta apliecības numurs atrodas 3. kolonnā un cikls sākas no 2. rindas, jo 1. rinda ir virsraksti

    if student_id is None: #lai neizveidotu qr kodu ar tukšu apliec. nr. un neveidojas lapa pdf failā ar tukšu qr kode. tukšas rindas tiek izlaistas
        continue
    
    qr.add_data(student_id) # studenta apliecības numurs tiek ievietotsqr kodā 
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    gatavs_qr_kods = f"qr_{student_id}.png" # izveidots qr kods ir ar nosaukumu qr_studenta apliecības numurs.png 
    img.save(f"qr kodi (attēli)/{gatavs_qr_kods}") #gatavs qr kods saglabājās kā png fails mapē qr kodi (attēli)

    pdf.setFont("DejaVu", 18)
    pdf.drawCentredString(105 * mm, 275 * mm, "Ieskaites darbs")

    pdf.setFont("DejaVu", 10)
    pdf.drawString(20 * mm, 260 * mm, "Ieskaites darba uzdevums: Uzrakstiet pārspriedumu (150 vārdi) par tēmu:")
    pdf.drawCentredString(105 * mm, 250 * mm, "Kāpēc laika plānošana bieži sagādā grūtības?")

    pdf.drawImage(f"qr kodi (attēli)/{gatavs_qr_kods}", 160 * mm, 255 * mm, width=35 * mm, height=35 * mm) # qr kods kā attēls tiek ievietots uz lapas pdf failā noteiktā lapas pozīcijā
    pdf.setLineWidth(0.4)
    
    for y in range(20, 250, 10): # šic cikls zimē līnijas ar atstarpi 10mm, lai ir vieglāk rakstīt eseju uz papīra (vienkarši lai dokuments būtu skaistāks)
        pdf.line(20 * mm, y * mm, 190 * mm, y * mm)

    pdf.showPage() # aizver lapu un sāk nakāmo lapu pdf failā

pdf.save()