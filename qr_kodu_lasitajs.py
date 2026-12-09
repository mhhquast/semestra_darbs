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
#directory = Path(__file__).parent / "qr kodi (attēli)"
#directory = "semestra_darbs"  #tiek definēta mape kur atrodas visi iepriekš uztaisītie qr kodi

directory = os.path.join(os.path.dirname(__file__), "noskenētas_lapas")

detector = cv2.QRCodeDetector()   #izveido objektu kas detektē qr kodus caur cv2 pakotni


apliecibasnr = []
visi_atteli = []

for root, dirs, files in os.walk(directory):
    for filename in files:
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):

            filepath = os.path.join(root, filename)   #saglabā faila nosaukumu un vietu kur fails atrodas kā vienu mainīgo

            qrkodu = cv2.imdecode(
                np.fromfile(filepath, dtype=np.uint8),    #nolasa qr kodus attelos un papildus tam jau tiek nolasits pats attels, lai nav atseviski janolasa tas
                cv2.IMREAD_COLOR
            )

            if qrkodu is None:        #ja attēlos cv2 nevar detektet qr kodus vai attelus tad tiek izlaists cikls
                continue

         
            data, points, straight_qrcode = detector.detectAndDecode(qrkodu)   #izmanto iebuveto cv2 qr koda detektešan

            if data:
                apliecibasnr.append(data)
            else:
                print("QR kods nav atrasts")

       
            visi_atteli.append(qrkodu)


        
        #    if qrkodu is None:
         #       print("Attēlu nevar nolasīt:", filepath)
         #       continue

          #  rezultats = decode(qrkodu)

          #  if not rezultats:
           #     print("QR kods nav atrasts:", filepath)
            #    continue

            #for code in rezultats:
             #   qrkodu_teksts = code.data.decode("utf-8")


              #  apliecibasnr.append(qrkodu_teksts)
      #  attelu_teksts=[]
       # attels= Image.open(filepath)  #tiek atverts atverts  
       # teksts_no_atteliem= pytesseract.image_to_string(filepath) #caur pytesseract.image_to_string no iepriekš atvertajiem atteliem tiek automatiski noskenets attēlā esošais teksts un saglabāts kā str
       # attelu_teksts.append(teksts_no_atteliem)# pievieno katra attēlā esošo tekstu str vienā sarakstā



        
           
#for root, dirs, files in os.walk(directory):
 #   for filename in files:
   
  #      if filename.endswith(".png"): #pārbauda vai faili ir png
   #         qrkodi = cv2.imread(os.path.join(directory, filename))  #caur cv2 paketi tiek lasīti qr kodu faili. tiek apvienota dotā faila direktorija ar faila nosaukumu, kas atļauj precīzāk python atrast vajadzīgos failus/attēlus


        
    #        for code in decode(qrkodi):          #izveido ciklu kur katru lasītais qr kods tiek dekodēts ar pyzbar.pyzbar moduļa palīdzību
     #           qrkodu_teksts = code.data.decode("utf-8")
      #          apliecibasnr.append(qrkodu_teksts)  #sarakstā apliecibasnr tiek pieliktas iegūtās qr vērtības
			
print(apliecibasnr)		


studenti= lasa_excel_failu()   #no faila qr_kodu_un_pdf_failu_generacija tiek importēta funkcija lasa_excel_failu kurā tiek saglabāti studenti vārdi, uzvārdi un apliecibas nr kā objekti

vards_uzvards = []
for i in apliecibasnr:
    for students in studenti:    #ciklā tiek apskatīts katrs students ojekts un tad salīdzināts ja apliecības nr sakrīt tad tiek izmantots tā vārds un uzvārds
        if students.apliecības_numurs == i:
          vards= students.vārds
          uzvards= students.uzvārds
          vards_uzvards.append([vards, uzvards])
	
print(vards_uzvards)		


for saturs, faila_nosaukums in zip(visi_atteli, vards_uzvards):   #vienlaikus paņem vienu elementu no abiem sarakstiem, lai nebūtu cikls ciklā kas izveidot vairāk pdf failu nekā vajadzētu

    faila_nos1= " ".join(faila_nosaukums)                          #tagad komata vieta vards un uzvards tiek savienots ar space
    
    
    
    attels_rgb= cv2.cvtColor(saturs, cv2.COLOR_BGR2RGB)# lai FPDF saprastu OpenCV formatu, cv2 formats tiek parveidots uz pil
    pil_attels= Image.fromarray(attels_rgb)
    pdf= FPDF()
    pdf.add_page()
    pdf.image(pil_attels, x=10, y=10, w=190, h=277, keep_aspect_ratio=True)     #parveidotais attels tiek ieliks pdf failos, bet ar a4 lapas izmeriem
    pdf.output(faila_nos1+ ".pdf")





