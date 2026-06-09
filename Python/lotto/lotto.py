fajl = open("Python/lotto/lotto.txt", "r", encoding="utf-8")
tartalom = fajl.read()
fajl.close()
uj_tartalom = tartalom.strip()
sorok = uj_tartalom.splitlines()
hetek = len(sorok)
print("Hetek száma:", hetek)

print("Nyerőszámok (hétenként):")
nyeroszamok = []
for i in range(len(sorok)):
    szamok = sorok[i].split()
    for j in range(len(szamok)):
        szamok[j] = int(szamok[j])
    nyeroszamok.append(szamok)
    print(i+1, szamok)

szamlalo = {}
for sor in nyeroszamok:
    for sz in sor:
        if sz in szamlalo:
            szamlalo[sz] += 1
        else:
            szamlalo[sz] = 1

maxdb = 0
leggyakoribb = []
for sz, db in szamlalo.items():
    if db > maxdb:
        maxdb = db
        leggyakoribb = [sz]
    elif db == maxdb:
        leggyakoribb.append(sz)
print("Leggyakoribb szám(ok):", leggyakoribb, "(" + str(maxdb) + " alkalommal)")

print("Adj meg 5 számot szóközzel elválasztva (1-90):")
while True:
    be = input().strip().split()
    if len(be) != 5:
        print("Kérlek, 5 számot adj meg!")
        continue
    tipp = []
    ervenyes = True
    for x in be:
        if x.isdigit():
            tipp.append(int(x))
        else:
            ervenyes = False
            break
    if not ervenyes:
        print("Csak számokat adj meg!")
        continue
    if len(set(tipp)) != 5:
        print("A számok ne ismétlődjenek!")
        continue
    break

print("Találatok hetente:")
legjobb = 0
for i in range(len(nyeroszamok)):
    talalat = 0
    for sz in nyeroszamok[i]:
        if sz in tipp:
            talalat += 1
    print(i+1, "hét:", talalat, "találat")
    if talalat > legjobb:
        legjobb = talalat
print("Legjobb találat:", legjobb)

rendezett = sorted(szamlalo.items(), key=lambda x: x[1], reverse=True)
topi5 = [str(x[0]) for x in rendezett[:5]]
tippfile = open("Python/lotto/tipp.txt", "w", encoding="utf-8")
tippfile.write(" ".join(topi5))
tippfile.close()
print("Tuti tipp elmentve a tipp.txt-be:", topi5)