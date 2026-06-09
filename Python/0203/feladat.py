#Készíts programot, mely a 4 alapművelet gyakorlásához készít feladatlapot a feladat.txt fájlba.
#- Kérd be a műveletet és azt, hogy hány feladatot kér a user! (pl.: összeadás (+), 20 feladat)
#- A feladatok soronként jelenjenek meg a fájlban: pl.: x+y=

import random

muvelet = input("Művelet:")
db = int(input("Feladatok száma:"))

fajl=open("0203/feladat.txt", "w", encoding="UTF-8")

for i in range(db):
    a = random.randint(1,10)
    b = random.randint(1,10)
    fajl.write(str(a) + muvelet + str(b) + "=\n")

fajl.close()