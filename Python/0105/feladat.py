'''Lbevasarlo=["tej","kenyér","tojás","sajt","alma"]

Lbevasarlo.insert(2,"Vaj")

print(Lbevasarlo)

Lbevasarlo.remove("Vaj")

print(Lbevasarlo)

if "Vaj" in Lbevasarlo:
    print("Van vaj a listában.")
else:
    print("Nincs vaj a listában.")'''

'''Lpista=[3,2,4,5,6]
Llista=[8,3,7,8,3]

eredmeny=list(set(Lpista+Llista))

print(eredmeny)'''

'''Lfiz=[12995,11786,21850,14561,889,7600,6999,18370,8120]

kiadas=sum(Lfiz)
print("Kiadás:",kiadas)

atlag=kiadas/len(Lfiz)

print("Átlag:",atlag)'''

import random

Lnevek=[]

Lnevek.append("Levente")
Lnevek.append("Barnabás")
Lnevek.append("Laci")

gyoztes=random.choice(Lnevek)


print(Lnevek)
print(gyoztes)