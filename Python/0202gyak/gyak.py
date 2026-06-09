#1. Hány nap adatai vannak a fájlban?

fajl=open("0202gyak/homerseklet.txt","r",encoding="UTF-8")

tartalom=fajl.read()
uj_tartalom=tartalom.strip()

Lszamok=uj_tartalom.split()
for i in range(len(Lszamok)):
    Lszamok[i]=float(Lszamok[i])
print(Lszamok)

nap=len(Lszamok)
print("Ennyi nap adatai vannak a fájlban:",nap)

#2. Mennyi volt az átlaghőmérséklet?

atlagho=sum(Lszamok)/len(Lszamok)
print("Átlaghőmérséklet:",atlagho)

#3. Melyik nap volt a leghidegebb?
leghidegebb=min(Lszamok)
leghidegebbnap=Lszamok.index(leghidegebb)
print("Leghidegebb nap:",leghidegebbnap)