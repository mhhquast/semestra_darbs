import cv2
from pyzbar.pyzbar import decode
import os
import pandas as pd
import numpy as np
from fpdf import FPDF
import pytesseract
from qr_kodu_un_pdf_failu_generacija import lasa_excel_failu
from PIL import Image
from pathlib import Path


directory = os.path.join(os.path.dirname(__file__), "noskenētas_lapas")   #tiek definēta viena direktorija kur meklēt noskenētās lapas

detector = cv2.QRCodeDetector()   #izveido objektu kas detektē qr kodus caur cv2 pakotni


apliecibasnr = []  #izveidoti saraksti kur saglabāt noskenēto lapu apliecības nr un pašus attēlus, lai vēlāk izmantotu vārda un uzvārda atrašanā un pdf failu izveidošanā
visi_atteli = []

for root, dirs, files in os.walk(directory):      #os.walk(directory) automatiski iziet definētajam directory cauri un tā apašmapēm, kur atrodas noskenētās lapas
    for filename in files:
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):   #pārbauda vai mapē ir png, jpg vai jpeg faili

            filepath = os.path.join(root, filename)   #saglabā faila nosaukumu un vietu kur fails atrodas kā vienu mainīgo

            qrkodu = cv2.imdecode(
                np.fromfile(filepath, dtype=np.uint8),    #nolasa qr kodus attelos un papildus tam jau tiek nolasits pats attels, lai nav atseviski janolasa tas
                cv2.IMREAD_COLOR
            )

            if qrkodu is None:        #ja attēlos cv2 nevar detektet qr kodus vai attelus tad tiek izlaists cikls
                continue

         
            data, points, straight_qrcode = detector.detectAndDecode(qrkodu)   #izmanto iebuveto cv2 qr koda detektešanai

            if data:                        #ja cv2 spēj nolasīt no qr koda informāciju, tad šī informācija un pats attēls tiek pievienots apliecibasnr un visi_atteli sarakstos
                apliecibasnr.append(data)
                visi_atteli.append(qrkodu)
                

            else:
                print("QR kods nav atrasts")
                continue

			
print(apliecibasnr)		


studenti= lasa_excel_failu()   #no faila qr_kodu_un_pdf_failu_generacija tiek importēta funkcija lasa_excel_failu kurā tiek saglabāti studenti vārdi, uzvārdi un apliecibas nr kā objekti

vards_uzvards = []
for i in apliecibasnr:
    for students in studenti:    #ciklā tiek apskatīts katrs students ojekts un tad salīdzināts ja apliecības nr sakrīt tad tiek izmantots tā vārds un uzvārds
        if students.apliecības_numurs == i:
          vards= students.vārds
          uzvards= students.uzvārds
          vards_uzvards.append([vards, uzvards])
          break
        else:                                 #tiek veikta pārbaude lai excel failā satur noskenētos qr koda apiecības nummurus
            print("studenta vārds un uzvārds nav atrasts:", i)
            vards_uzvards.append(None)
print(vards_uzvards)		


for saturs, faila_nosaukums in zip(visi_atteli, vards_uzvards):   #vienlaikus paņem vienu elementu no abiem sarakstiem, lai nebūtu cikls ciklā kas izveidot vairāk pdf failu nekā vajadzētu

    if faila_nosaukums is None:           #netiek papildus izveidoti tukši pdf faili, ja nav izveidots faila_nosaukums
        continue


    faila_nos1= " ".join(faila_nosaukums)                          #tagad komata vieta vards un uzvards tiek savienots ar space
        
    
    
    attels_rgb= cv2.cvtColor(saturs, cv2.COLOR_BGR2RGB) #tā kā cv2 noskenē png failus BGR krāsu paletē, tad to vajag pārveidot lai krāsas nemainītos un FPDF spētu tos uztvert
    pil_attels= Image.fromarray(attels_rgb)     #lai FPDF saprastu OpenCV formatu, cv2 formats tiek parveidots uz pil
    pdf= FPDF()                 #tiek izveidots pdf fails 
    pdf.add_page()
    pdf.image(pil_attels, x=10, y=10, w=190, h=277, keep_aspect_ratio=True)     #parveidotais attels tiek ieliks pdf failos, bet ar a4 lapas izmeriem
    os.makedirs("Izpildītās_darba_lapas", exist_ok=True)      #izveidojas jauns directory, kur saglabāt pdf failus un ja jau eksistē šāds directory tad netiks izveidots jauns
    pdf.output(os.path.join("Izpildītās_darba_lapas", faila_nos1 + ".pdf"))   #izveido pdf failu tieši jaunizveidotajā directory ar pareizo nosaukumu





