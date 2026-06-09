'''A mellékelt txt-ben diákok neve, életkora és magassága (cm) található ";"-vel elválasztva.
- Hány diák adata található a txt-ben?
- Ki a legmagasabb az osztályban?
- Mennyi az osztály átlag életkora?
A válaszokat a valasz.txt-be írd bele!'''

fajl=open("0217/diakok.txt", "r", encoding="UTF-8")
sorok = fajl.readlines()
fajl.close()

db=len(sorok)
eletkor_osszeg = 0
max_magassag = 0
max_nev = ""
for sor in sorok:
    adat=sor.split(";")
    nev=adat[0].strip()
    eletkor=int(adat[1].strip())
    magassag = int(adat[2].strip())
    eletkor_osszeg += eletkor
    if magassag>max_magassag:
        max_magassag=magassag
        max_nev=nev

atlag = eletkor_osszeg / db

fajl = open("0217/valasz.txt", "w", encoding="UTF-8")
fajl.write(f"Diákok száma: {db}\n")
fajl.write(f"Legmagasabb: {max_nev}\n")
fajl.write(f"Átlag életkor: {atlag}")
fajl.close()