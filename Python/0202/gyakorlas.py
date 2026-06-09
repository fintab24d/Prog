'''import random

fajl=open("0202/jegyek.txt","w",encoding="UTF-8")

for i in range(10):
    fajl.write(str(random.randint(1,5))+"\n") 


fajl.close()'''

fajl=open("0202/jegyek.txt","r",encoding="UTF-8")

tartalom=fajl.read()
uj_tartalom=tartalom.strip()
print(uj_tartalom)

Lszamok=uj_tartalom.split()
for i in range(len(Lszamok)):
    Lszamok[i]=int(Lszamok[i])
print(Lszamok)
print("Jegyek átlaga:",sum(Lszamok)/len(Lszamok))
print("Bukások száma:",Lszamok.count(1))
fajl.close()