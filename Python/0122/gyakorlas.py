'''1, Tölts fel egy 10 elemű listát 0-9 közötti véletlen számokkal!
- hány páratlan van benne?
- távolítsd el az ismétlődőket!
- van olyan szám, ami nem szerepel a listában? (0-9)'''
import random
'''Lrandom=[]
Lparatlan=[]
Lismetlodo=[]

for i in range(10):
    Lrandom.append(random.randint(0,9))

for szam in (Lrandom):
    if szam%2 != 0:
        Lparatlan.append(szam)

for ismetlodo in list(set(Lrandom)):
    if Lrandom.count(ismetlodo) > 1 and ismetlodo not in Lismetlodo:
        Lismetlodo.append(ismetlodo)

Lrandom_unique = []
for szam in Lrandom:
    if szam not in Lrandom_unique:
        Lrandom_unique.append(szam)
Lrandom = Lrandom_unique



print(len(Lparatlan),"páratlan van benne.")
print("Ismétlődő számok:", Lismetlodo)
print("Lista ismétlődők nélkül:", Lrandom)

hianyzo_szamok = [x for x in range(10) if x not in Lrandom]
print("Hiányzó számok:",hianyzo_szamok)'''

'''2, Készíts egy listát, amiben eltárolod, hogy egy mondatban milyen hosszúak a szavak!
pl.:
mondat = ;A programozás logikus gondolkodást fejleszt;
KIMENET:
[1, 11, 7, 12, 8]'''

'''mondat = input("Mondat: ")
Lhossz = []

szavak = mondat.split()
for szo in szavak:
    Lhossz.append(len(szo))

print(Lhossz)'''


'''3, Kérj be egy számot, és írd ki mennyi a számjegyeinek összege!'''
'''szam = input("Szám: ")
osszeg = sum(int(jegy) for jegy in szam)
print("A számjegyek összege:",osszeg)'''


'''4, Olvass be egy mondatot, és döntsd el, hogy az milyen típusú! (kijelentő, kérdő, felszólító/óhajtó)'''
'''mondat = input("Mondat: ")

if mondat.endswith("?"):
    print("Kérdő mondat")
elif mondat.endswith("!"):
    print("Felszólító/óhajtó mondat")
elif mondat.endswith("."):
    print("Kijelentő mondat")
else:
    print("Ismeretlen típus")'''


'''5, Kérj be számokat a usertől, addig amig a „stop” szót nem írja be!
- Hány számot olvastunk be?
- Mennyi a legnagyobb és a legkisebb közötti különbség?
- Melyek a 3-al oszthatóak a beolvasottak közül?'''
Lszamok = []
while True:
    be = input("Szám (vagy 'stop'): ")
    if be == "stop":
        break
    Lszamok.append(int(be))

print("Beolvasott számok:",len(Lszamok))
print("Legnagyobb:",max(Lszamok), "Legkisebb:", min(Lszamok))
print("Különbség:",max(Lszamok) - min(Lszamok))

oszthato3 = [x for x in Lszamok if x % 3 == 0]
print("3-al oszthatóak:",oszthato3)