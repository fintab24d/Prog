'''1, A fájlban egész számok találhatóak szóközzel elválasztva!
- Hány szám van összesen?
- Milyen tartományból vannak a számok?
- Mennyi a számok átlaga?
- Válogasd szét pozitiv.txt és negatív.txt fájlokba a számokat!'''

fajl1=open("0205/szamok.txt","r")
fajl2=open("0205/pozitiv.txt","w")
fajl3=open("0205/negativ.txt","w")
tartalom=fajl1.read()
szamok=tartalom.split()
for i in range(len(szamok)):
    szamok[i]=int(szamok[i])
db=(len(szamok))
print(db,"db szám van összesen.")

tartomany=min(szamok),max(szamok)
print("Tartomány:",tartomany)

atlag=sum(szamok)/len(szamok)
print("Átlag:",atlag)

pozitiv = []
negativ = []
for szam in szamok:
    if szam > 0:
        pozitiv.append(szam)
    elif szam < 0:
        negativ.append(szam)

strpozitiv=list(map(str,pozitiv))
strnegativ=list(map(str,negativ))
spozitiv=' '.join(strpozitiv)
snegativ=' '.join(strnegativ)
fajl2.write(strpozitiv)
fajl3.write(strnegativ)
fajl1.close()
fajl2.close()
fajl3.close()