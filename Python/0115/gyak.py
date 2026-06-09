'''1, Javítsd ki a listában lévő számokat! (,->.)
szamok=["3,24","1,33","4,5","3,33","4,25"]
- mennyi az átlag?'''

szamok=["3,24","1,33","4,5","3,33","4,25"]

szamok=[s.replace(",",".") for s in szamok]

for i in range(len(szamok)):
  
    szamok[i] = float(szamok[i])

atlag= sum(szamok)/len(szamok)

print("Átlag:",atlag)


'''2, Készíts programot, mely beolvas egy tetszőleges szöveget!
Ha a szövegben vannak számok is, akkor azokat válogassa ki, és írja ki az összegüket!'''

szoveg=input("Írj be egy szöveget:")
szamok = [int(karakter) for karakter in szoveg if karakter.isdigit()]

if szamok:
    osszeg=sum(szamok)
    print("A szövegben talált számok:",szamok)
    print("Ezek összege:",osszeg)

'''3, Készíts programot, mely beolvas egy szót, és megvizsgálja, hogy az palindrom e?'''

szo = input("Írj be egy szót:")

if szo==szo[::-1]:
    print("A szó palindrom.")
else:
    print("A szó nem palindrom.")