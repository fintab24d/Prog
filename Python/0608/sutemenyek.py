class Sutemeny:
    def __init__(self, nev: str, tipus: str, ar: int):
        self.nev = nev
        self.tipus = tipus
        self.ar = ar

sutemenyek = []

fajl = open("Python/0608/cuki.txt", encoding="utf-8")
for sor in fajl:
    sor = sor.strip()
    if sor:
        adatok = sor.split(";")
        nev = adatok[0]
        tipus = adatok[1]
        ar = int(adatok[2])
        
        sutemeny = Sutemeny(nev, tipus, ar)
        sutemenyek.append(sutemeny)

fajl.close()

print("A cuki.txt-ben összesen", len(sutemenyek), "darab sütemény található.")

vegyes_ar = 0
for sutemeny in sutemenyek:
    if sutemeny.tipus == "vegyes":
        vegyes_ar += sutemeny.ar

print("A vegyes sütemények ára összesen", vegyes_ar, "Ft.")

akcio_fajl = open("akciosTortak.txt", "w", encoding="utf-8")

for sutemeny in sutemenyek:
    if sutemeny.tipus == "torta" and sutemeny.ar < 10000:
        csökkentett_ar = int(sutemeny.ar * 0.9)
        akcio_fajl.write(sutemeny.nev + ";" + str(csökkentett_ar) + "\n")

akcio_fajl.close()