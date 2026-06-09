'''- Kérd be 3 autó adatait (típus, szín, ár)!
- Az autók adatainak tárolására hozz létre megfelelő adatszerkezetet, és a feladatokat osztályok segítségével old meg!
- Írasd ki a draga.txt fájlba a következő formátumban: "XY típusú z színű autó a legdrágább: s Ft"
- User tudjon szín alapján keresni!
- A kereskedésben mennyi az autók összértéke?'''

class Auto:
    def __init__(self, tipus, szin, ar):
        self.típus = tipus
        self.szín = szin
        self.ar = ar

Lautok = []

for i in range(1, 4):
    tipus = input("Típusa:")
    szin = input("Színe:")
    ar = int(input("Ára:"))
    auto = Auto(tipus, szin, ar)
    Lautok.append(auto)

legdragabb = max(Lautok, key=lambda x: x.ar)
fajl = open("Python/0420/draga.txt", "w", encoding="UTF-8")
fajl.write(f"{legdragabb.típus} típusú {legdragabb.szín} színű autó a legdrágább: {legdragabb.ar} Ft")
fajl.close()

keresett_szin = input("Milyen színű autót keresel?")
for auto in Lautok:
    if auto.szín.lower() == keresett_szin.lower():
        print(f"Találat: {auto.típus} - {auto.szín} - {auto.ar} Ft")

osszertek = sum(auto.ar for auto in Lautok)
print(f"Az autók összértéke: {osszertek} Ft")