'''Diak.txt fájlban diákok adatai találhatóak! (név;osztály;tanulmányi átlag)
Írj programot gyak0413.py néven!
Készíts osztályt a diákok adataira!


Olvasd be a fájl adatait egy megfelelő adatszerkezetbe (pl.
lista).

·  Hány fős a csoport?
·  Mennyi a csoportátlag?
·  Ki a legjobb tanuló, és mennyi az átlaga?
·  9-12-ig minden évfolyamról van tanuló a csoportban? Ha nem, melyik hiányzik?'''


class Diak:
    def __init__(self, nev, osztaly, jegy):
        self.nev = nev
        self.osztaly = osztaly
        self.jegy = float(jegy)

fajl = open("Python/0413/diak.txt","r",encoding="UTF-8")
sorok = fajl.readlines()
fajl.close()

diakok = []
for sor in sorok:
    sor = sor.strip()
    if sor:
        adat = sor.split(";")
        diak = Diak(adat[0], adat[1], adat[2])
        diakok.append(diak)

print("Hány fő:", len(diakok))

osszeg = 0
for d in diakok:
    osszeg = osszeg + d.jegy
print("Csoport átlag:", osszeg/len(diakok))

legjobb = diakok[0]
for d in diakok:
    if d.jegy > legjobb.jegy:
        legjobb = d
print("Legjobb:", legjobb.nev, legjobb.jegy)

evfolyamok = []
for d in diakok:
    evf_szoveg = d.osztaly[:-1] 
    if evf_szoveg.isdigit():
        evf_szam = int(evf_szoveg)
        if evf_szam not in evfolyamok:
            evfolyamok.append(evf_szam)

print("Jelen évfolyamok:", ", ".join(str(ev) for ev in sorted(evfolyamok)))

hianyzok = []
for evf in range(9,13):
    if evf not in evfolyamok:
        hianyzok.append(str(evf))

if hianyzok:
    print("Hiányzó évfolyam:", ", ".join(hianyzok))
else:
    print("Minden évfolyam megvan!")