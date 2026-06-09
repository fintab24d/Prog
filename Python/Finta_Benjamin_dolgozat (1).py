'''Osztályzatok, javítási lehetőség:
Egy diák félév során összegyűjtött jegyei láthatóak.

Feladatok:
- Számold ki az átlagot!
- Ha a tanuló átlaga x.5-ed, akkor kérdezzük meg, 
hogy szeretne e javítani a jobb jegyért!
Ha igen, akkor a javítás eredménye alapján számoljunk 
új átlagot, ha nem, akkor a rosszabb jegyet kapja! 
Hányasra zártuk félévkor?'''

'''Ljegyek = [2, 2, 4, 5, 5, 3]

atlag=sum(Ljegyek)/len(Ljegyek)
print("Átlag:",atlag)

if atlag % 1 == 0.5:
    kerdes=input("Szeretnél javítani?")
    if kerdes=="Igen":  
        javitas=int(input("Javítás eredménye:"))
        Ljegyek.append(javitas)
        atlag=sum(Ljegyek)/len(Ljegyek)
        jegy=round(atlag/1)
        print("Jegyed:",jegy)

    else:
        jegy=atlag//1
        print("Jegyed:",jegy)'''



#-----------------------------------------------------------------

'''Pénzköltés 
Egy hét pénzköltéseinek feljegyzése (hétfőtől-vasárnapig) látható.

Feladatok:
- Számold ki mennyi volt a napi átlagos költés!
- Írd ki, hány alkalommal voltak 2000 Ft felett a költések!
- Melyik nap költötte a legtöbbet?
- A szülök a hét elején adtak zsebpénzt (kérjük be a felhasználótól). 
Maradt ebből a pénzből a következő hétre, ha igen, mennyi?'''

'''Lkoltesek = ["1200", "1500", "0", "900", "1400", "3150","0"]
Lkoltesek = [1200,1500,0,900,1400,3150,0]

atlag=sum(Lkoltesek)/len(Lkoltesek)
print("Átlag:",atlag)
db=0
for koltes in Lkoltesek:
    if koltes>2000:
        db+=1

print("2000 Ft feletti vásárlások száma:",db)

maxkoltes=max(Lkoltesek)
maxindex=Lkoltesek.index(maxkoltes)
nap=maxindex+1
print(nap,"-dik napon költötted a legtöbbet")

zsebpenz=int(input("Zsebpénz:"))
osszkoltes=sum(Lkoltesek)
marad=zsebpenz - osszkoltes

if marad > 0:
    print("Ennyi pénz maradt:",marad)
else:
    print("Nem maradt pénz.")'''

#-----------------------------------------------------------------

'''Hőmérsékletek elemzése
Generálj egy listát 1 év havi átlaghőmérsékleteire 
egészre értékre kerekítve! 
(-20 és +40 fok között)
Feladatok:
- Számold meg, hány fagyos hónap volt (0 °C alatt)!
- Számold ki az átlaghőmérsékletet!
- Írd ki a legmelegebb és leghidegebb hónapot!
- Ha volt 30 °C feletti érték, írd ki: "Hőség volt ebben a hónapban!"'''

'''import random


honapok = ["Január", "Február", "Március", "Április", "Május", "Június", "Július", "Augusztus", "Szeptember", "Október", "November", "December"]


homersekletek = []
for i in range(12):
    szam = random.randint(-20, 40)
    homersekletek.append(szam)

print("A mért hőmérsékletek:", homersekletek)


fagyos_db = 0
for fok in homersekletek:
    if fok < 0:
        fagyos_db = fagyos_db + 1

print("Fagyos hónapok száma:", fagyos_db)


osszeg = 0
for fok in homersekletek:
    osszeg = osszeg + fok
atlag = osszeg / 12

print("Az év átlaghőmérséklete:", round(atlag, 2))

legmelegebb = homersekletek[0]
leghidegebb = homersekletek[0]

for fok in homersekletek:
    if fok > legmelegebb:
        legmelegebb = fok
    if fok < leghidegebb:
        leghidegebb = fok

print("A legmelegebb érték:", legmelegebb, "fok")
print("A leghidegebb érték:", leghidegebb, "fok")


for i in range(len(homersekletek)):
    if homersekletek[i] > 30:
        print("Hőség volt ebben a hónapban:", honapok[i], "-", homersekletek[i], "fok")'''
