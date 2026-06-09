'''szo = input("Adj meg egy szót: ")
print(szo[::-1])'''

'''szo = input("Adj meg egy szót: ")
eredmeny = ""

for i in range(len(szo)):
    # Az (i + 1) azért kell, mert az indexelés 0-tól indul
    if (i + 1) % 3 != 0:
        eredmeny += szo[i]

print(eredmeny)'''

'''szo1 = input("Adj meg egy szót: ")
szo2 = input("Adj meg egy másik szót: ")

if len(szo1) <= len(szo2):
    rovid, hosszu = szo1, szo2
else:
    rovid, hosszu = szo2, szo1

if rovid in hosszu:
    print("A rövidebb szó ('{rovid}') benne van a hosszabbikban ('{hosszu}').")
else:
    print("A rövidebb szó ('{rovid}') NEM szerepel a hosszabbikban.")'''


'''szoveg = input("Adj meg egy szöveget: ")
darab = szoveg.count('s')
print(f"A szövegben {darab} darab kis 's' betű van.")'''