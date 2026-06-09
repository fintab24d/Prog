import random

Lszam=[]

for i in range(10):
    Lszam.append(random.randint(0,20))

print(Lszam)

vane=False

for i in range(0,9,1):
    if((Lszam[i])*2==Lszam[i+1]):
        vane=True
if(vane):
   print("Van olyan szám, amit a duplája követ.")
else:
    print("Nincs olyan szám, amit a duplája követ.")