import cv2
from pyzbar.pyzbar import decode
import os
import pandas as pd
import numpy as np
from fpdf import FPDF



from pathlib import Path
#directory = Path(__file__).parent / "qr kodi (attēli)"
#directory = "semestra_darbs"  #tiek definēta mape kur atrodas visi iepriekš uztaisītie qr kodi

directory = os.path.join(os.path.dirname(__file__), "qr kodi (attēli)")

apliecibasnr =[]
for root, dirs, files in os.walk(directory):
    for filename in files:
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):


            filepath = os.path.join(root, filename)

            qrkodu = cv2.imdecode(
            np.fromfile(filepath, dtype=np.uint8),
                cv2.IMREAD_COLOR)

            if qrkodu is None:
                print("Attēlu nevar nolasīt:", filepath)
                continue

            rezultats = decode(qrkodu)

            if not rezultats:
                print("QR kods nav atrasts:", filepath)
                continue

            for code in rezultats:
                qrkodu_teksts = code.data.decode("utf-8")
                apliecibasnr.append(qrkodu_teksts)
#for root, dirs, files in os.walk(directory):
 #   for filename in files:
   
  #      if filename.endswith(".png"): #pārbauda vai faili ir png
   #         qrkodi = cv2.imread(os.path.join(directory, filename))  #caur cv2 paketi tiek lasīti qr kodu faili. tiek apvienota dotā faila direktorija ar faila nosaukumu, kas atļauj precīzāk python atrast vajadzīgos failus/attēlus


        
    #        for code in decode(qrkodi):          #izveido ciklu kur katru lasītais qr kods tiek dekodēts ar pyzbar.pyzbar moduļa palīdzību
     #           qrkodu_teksts = code.data.decode("utf-8")
      #          apliecibasnr.append(qrkodu_teksts)  #sarakstā apliecibasnr tiek pieliktas iegūtās qr vērtības
			
print(apliecibasnr)		

df = pd.read_excel('studentu saraksts.xlsx')  #caur pandas tiek importēts xlsx fails



vards_uzvards = []
for i in apliecibasnr:
    for index, row in df.iterrows():
        if str(row["Apliecības numurs"]) == i:
            vards = row["Vārds"]
            uzvards = row["Uzvārds"]

            vards_uzvards.append([vards, uzvards])
	
print(vards_uzvards)		



for faila_nosaukums in vards_uzvards:
    
    
    faila_nos1= "".join(faila_nosaukums)#tagad komata vieta vards un uzvards tiek savienots ar space
    pdf= FPDF()
    pdf.add_page()
    pdf.output(faila_nos1+ ".pdf")





