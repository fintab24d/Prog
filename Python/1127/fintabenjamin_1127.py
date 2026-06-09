import math
import random

'''
1.
alakzat=input("Mit szeretnél kiszámítani?:")

if alakzat == "kör":
    sugar=float(input("Sugár:"))
    Tk=sugar**2*math.pi
    print(Tk)
elif alakzat == "négyzet":
    oldal=float(input("Oldal:"))
    Tn=oldal**2
    print(Tn)'''

'''
2.
nev=input("Neved:")
jelszo=input("Jelszó:")

if nev == "admin" and jelszo == "1234":
    print("Sikeres bejelentkezés")
elif nev != "admin" and jelszo == "1234":
    print("Ismeretlen felhasználó")
elif nev == "admin" and jelszo != "1234":
    print("Hibás jelszó")
else:
    print("Helytelen adatok")'''

'''
3.
osszeg=int(input("Vásárlási összeg:"))
kedvezmeny=0

if osszeg<10000:
    print(osszeg)
elif osszeg>10000 and osszeg<20000:
    kedvezmeny=osszeg*0.05
elif osszeg>20000:
    kedvezmeny=osszeg*0.1

fizetendo=osszeg-kedvezmeny
print(fizetendo)'''

'''
4.
kocka1=random.randint(1,6)
kocka2=random.randint(1,6)

osszeg=kocka1+kocka2

if osszeg>9:
    print("Nagy dobás!")
elif 6<= osszeg <= 9:
    print("Közepes dobás.")
else:
    print("Kicsi dobás.")'''