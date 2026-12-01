import cv2
from pyzbar.pyzbar import decode
import os
import pandas as pd

directory = "C:/Users/blumb/Desktop/semestra darbs"  #tiek definēta mape kur atrodas visi iepriekš uztaisītie qr kodi

apliecibasnr =[]
for filename in os.listdir(directory):
	if filename.endswith(".png"): #pārbauda vai faili ir png
		qrkodi = cv2.imread(os.path.join(directory, filename))  #caur cv2 paketi tiek lasīti qr kodu faili. tiek apvienota dotā faila direktorija ar faila nosaukumu, kas atļauj precīzāk python atrast vajadzīgos failus/attēlus


      
		for code in decode(qrkodi):          #izveido ciklu kur katru lasītais qr kods tiek dekodēts ar pyzbar.pyzbar moduļa palīdzību
			qrkodu_teksts = code.data.decode("utf-8")
			apliecibasnr.append(qrkodu_teksts)  #sarakstā apliecibasnr tiek pieliktas iegūtās qr vērtības
			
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



