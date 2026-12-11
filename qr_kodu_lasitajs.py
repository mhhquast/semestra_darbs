import cv2
from pyzbar.pyzbar import decode
import os
import pandas as pd
import numpy as np
from fpdf import FPDF
from qr_kodu_un_pdf_faila_generacija import lasa_excel_failu
from PIL import Image
from pathlib import Path


directory = os.path.join(os.path.dirname(__file__), "noskenētas_lapas")   #Tiek definēta viena direktorija, kur meklēt noskenētās lapas

detector = cv2.QRCodeDetector()   #Izveido mainīgo, kas detektē qr kodus caur cv2 pakotnes iebūvēto detektoru un papildus tam spēj nolasīt attēlus


apliecibasnr = []  #Izveidoti saraksti, kur saglabāt noskenēto lapu apliecības nr un pašus attēlus, lai vēlāk izmantotu vārda un uzvārda atrašanā un pdf failu izveidošanā
visi_atteli = []

for root, dirs, files in os.walk(directory):      #os.walk(directory) automatiski iziet definētajam directory cauri un tā apašmapēm, kur atrodas noskenētās lapas
    for filename in files:                           #Izveidots cikls, kurā iziet cauri katram failam definētajā directory
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):   #Pārbauda vai mapē ir .png, .jpg vai .jpeg faili

            filepath = os.path.join(root, filename)   #Definē faila nosaukumu un vietu, kur fails atrodas kā vienu mainīgo, lai programma zinātu kur meklēt failus

            qrkodu = cv2.imdecode(                #Dekodē bināros datus attēlā
                np.fromfile(filepath, dtype=np.uint8),   #Nolasa attēla bināros datus un saglabā tos Numpy masīvā
                cv2.IMREAD_COLOR                         #Nolasa attēlu krāsu režīmā
            )

            if qrkodu is None:        #Ja attēlos cv2 nevar detektēt qr kodus vai attēlus, tad tiek izlaists cikls
                continue

         
            data, points, straight_qrcode = detector.detectAndDecode(qrkodu)   #Izmanto iebuvēto cv2 pakotnes funkciju qr koda detektešanai

            if data:                        #Ja cv2 spēj nolasīt no qr koda informāciju, tad šī informācija un pats attēls tiek pievienots apliecibasnr un visi_atteli sarakstos
                apliecibasnr.append(data)
                visi_atteli.append(qrkodu)
                

            else:
                print("QR kods nav atrasts")
                continue

			
print(apliecibasnr)		


studenti= lasa_excel_failu()   #No faila qr_kodu_un_pdf_failu_generacija tiek importēta funkcija lasa_excel_failu, kurā tiek saglabāti studenti vārdi, uzvārdi un apliecibas nr kā mainīgais

vards_uzvards = []
for i in apliecibasnr:
    for students in studenti:    #Ciklā tiek apskatīts katrs studenta objekta apliecības numura atribūts, pārbaudīts vai sakrīt ar Excel failā esošajiem datiem, ja sakrīt tad pie saraksta tiek pievienots tā cilvēka vārds un uzvārds
        if students.apliecības_numurs == i:
          vards= students.vārds
          uzvards= students.uzvārds
          vards_uzvards.append([vards, uzvards])
          break
    else:                                 #Tiek veikta pārbaude lai excel failā satur noskenētos qr koda apiecības nummurus
            print("studenta vārds un uzvārds nav atrasts:", i)
            vards_uzvards.append(None)     #Ja neatrod sakrītošu apliecības nummuru, tad sarakstā saglabā kā tukšu vietu, lai saglabātu elementu skaitu, lai nerastos problēma, ka nepareizajam apliecības nr piesaista nepareizo vārdu, uzvārdu
print(vards_uzvards)		


for saturs, faila_nosaukums in zip(visi_atteli, vards_uzvards):   #Vienlaikus paņem vienu elementu no abiem sarakstiem, lai jāveido papildus pāri un cikli

    if faila_nosaukums is None:           #Netiek papildus izveidoti tukši pdf faili, ja nav izveidots faila_nosaukums
        continue


    faila_nos1= " ".join(faila_nosaukums)                          #Komata vietā vārds un uzvārds tiek savienots ar " "(space)
        
    
    
    attels_rgb= cv2.cvtColor(saturs, cv2.COLOR_BGR2RGB) #Tā kā cv2 noskenē png failus BGR krāsu paletē, tad to vajag pārveidot, lai krāsu palete saglabātos kā oriģinālajā attēlā
    pil_attels= Image.fromarray(attels_rgb)     #lai FPDF saprastu OpenCV formatu, cv2 formāts tiek parveidots uz pil
    pdf= FPDF()                 #Tiek izveidots pdf fails 
    pdf.add_page()
    pdf.image(pil_attels, x=10, y=10, w=190, h=277, keep_aspect_ratio=True)     #Pārveidotais attēls tiek ielikts pdf failos, bet ar a4 lapas izmēriem un sākotnējām attēla proporcijām
    os.makedirs("Izpildītās_darba_lapas", exist_ok=True)      #Izveidojas jauns directory, kur saglabāt pdf failus un ja jau eksistē šāds directory, tad netiks izveidots jauns
    pdf.output(os.path.join("Izpildītās_darba_lapas", faila_nos1 + ".pdf"))   #Izveido pdf failu tieši jaunizveidotajā directory ar datiem no vards_uzvards kā nosaukumu





