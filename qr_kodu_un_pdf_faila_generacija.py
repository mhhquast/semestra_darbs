import openpyxl
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import qrcode
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

pdfmetrics.registerFont(TTFont("DejaVu", "fonts/DejaVuSans.ttf")) # Reģistrējot šo fontu, var izmantot latviešu valodas burtus pdf failā

class Students: # ar šo klasi ir ērtāk izmantot studentu datus (klases atribūti, t.i. - vārds, uzvārds un apliec. nr.) kodā
    def __init__(self, vārds, uzvārds, apliecības_numurs):
        self.vārds = vārds
        self.uzvārds = uzvārds
        self.apliecības_numurs = apliecības_numurs 
        
def lasa_excel_failu(): # ar šo funkciju python lasa excel failu un excel faila lapu, kur ir studentu vardu, uzvārdu un apliec. nr. saraksts
    excel_fails = openpyxl.load_workbook("studentu saraksts.xlsx")
    worksheet = excel_fails["saraksts"]
    studenti = []

    for row_number in range(2, worksheet.max_row + 1): # šic cikls izveido sarakstu, kurā katrs elements ir atsevišķs students, kuram ir savs vārds, uzvārds un apliec. nr.
        vārds = worksheet.cell(row=row_number, column=1).value
        uzvārds = worksheet.cell(row=row_number, column=2).value
        apliecības_numurs = worksheet.cell(row=row_number, column=3).value

        if vārds is None or uzvārds is None or apliecības_numurs is None: #lai neizveidotos qr kodi ar tukšu apliec. nr. tukšas rindas tiek izlaistas. ar šo nosacījumu var mierīgi rediģēt excel failu, un kods joprojām strādās
            continue

        objekts = Students(vārds, uzvārds, apliecības_numurs) # objekts - katrs atsevišķs students, kas pieder klasam Students, kuram ir savi atribūti (iekavās). 
        studenti.append(objekts)
    return studenti

def izveido_qr_kodu(students): # šī funkcija izveido qr kodu ar katra studenta apliecības numuru un saglabā tos mapē qr kodi (attēli) kā png failus
    qr = qrcode.QRCode(        # mainīgais izveidojas katru reizi, kad tiek izsaukta šī funkcija, jo citādāk katrā nakamajā qr kodā būs iepriekšaju studentu apliec. numuri
    version = 1, # ja version=1, tad qr kods ir 21x21 matrica 
    error_correction = qrcode.constants.ERROR_CORRECT_L, # Nosaka QR koda kļūdu labošanas līmeni: _L -> 7% no datiem var tikt atjaunoti
    box_size = 10, #Katra kvadrāta izmērs piksēļos
    border = 4) # qr koda apkārtējās apmales biezums
    qr.add_data(students.apliecības_numurs) # studenta apliecības numurs tiek ievietots qr kodā 
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    gatavs_qr_kods = f"qr_{students.apliecības_numurs}.png"
    img.save(f"qr kodi (attēli)/{gatavs_qr_kods}") #gatavs qr kods saglabājās kā png fails mapē qr kodi (attēli)
    return gatavs_qr_kods

def izveido_lapas_ar_noformējumu_pdf_failā(pdf, qr_kods_attēls): #šī funkcija veido lappuses noformējumu un ievieto tajā qr koda attēlu
    pdf.setFont("DejaVu", 18)
    pdf.drawCentredString(105 * mm, 275 * mm, "Ieskaites darbs")

    pdf.setFont("DejaVu", 10)
    pdf.drawString(20 * mm, 260 * mm, "Ieskaites darba uzdevums: Uzrakstiet pārspriedumu (150 vārdi) par tēmu:")
    pdf.drawCentredString(105 * mm, 250 * mm, "Kāpēc laika plānošana bieži sagādā grūtības?")

    pdf.drawImage(f"qr kodi (attēli)/{qr_kods_attēls}", 160 * mm, 255 * mm, width=35 * mm, height=35 * mm) # qr kods kā attēls tiek ievietots uz lapas pdf failā noteiktā lapas pozīcijā
    pdf.setLineWidth(0.4)
    
    for y in range(20, 250, 10): # šic cikls zimē līnijas ar atstarpi 10mm, lai ir vieglāk rakstīt eseju uz papīra (vienkarši lai dokuments būtu skaistāks)
        pdf.line(20 * mm, y * mm, 190 * mm, y * mm)

    pdf.showPage() # aizver lapu un sāk nakāmo lapu pdf failā

def izveido_dokumentu(): #šī funkcija izveido pdf failu, kur uz katras lapas it atsevišķa studenta qr kods
    pdf = canvas.Canvas("dokuments ar qr kodiem.pdf", pagesize=A4) #izveidojas pats dokuments ar A4 formata lapam 
    studentu_saraksts = lasa_excel_failu() # izsaucas funkcija, kura atgriež sarakstu ar studentiem un viņu datiem, pa kuru iterē zemāk uzrakstīts for cikls
    os.makedirs("qr kodi (attēli)", exist_ok=True) #izveidojas mape, kurā saglabājās izveidotie qr kodi. Ar parametru exist_ok=True programma neizdos kļūdu, ja mape jau eksistē

    for atsevišķs_students in studentu_saraksts: # šis cikls izveido qr kodu un dokumenta lapu katram studentam no studentu saraksta, ko atgriež funkcija lasa_excel_failu()
        qr_kods_attēls = izveido_qr_kodu(atsevišķs_students)
        izveido_lapas_ar_noformējumu_pdf_failā(pdf, qr_kods_attēls)

    pdf.save()

if __name__ == "__main__": # šis ir, lai dokuments (kuru izveido šis skripts) izveidotos tikai, ja šis skripts tiek palaists, un neveidotos, kad funkcijas no šī faila tiek importētas
    izveido_dokumentu()