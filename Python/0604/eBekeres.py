#beolvasás

szam=input("Kérek egy egyjegyű számot (0-9):")

#szam>=0 és szam<=9

#adatellenőrzés

while(szam>9 or szam<0):
    szam=int(input("Kérek egy egyjegyű számot (0-9):"))

print("Az ellenőrzött bekérés sikeres!")

if(szam%2==0):
    print("A bekért szám (",str(szam),") páros.")
else:
    print("A bekért szám (",str(szam),") páratlan.")