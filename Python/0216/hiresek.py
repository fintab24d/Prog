#!/usr/bin/env python3

class diákok:
    def __init__(self, név, magasság):
        self.név = név
        self.magasság = magasság

#-----------MAIN-----------
ldiák=[]

for i in range(3):
    név=input("Diák neve: ")
    magasság=int(input("Magassága: "))
    diák=diákok(név,magasság)
    ldiák.append(diák)


for diák in ldiák:
    print(diák.név, diák.magasság)

legmagasabb=max(ldiák, key=lambda diák: diák.magasság)

print(legmagasabb.nev)
print(legmagasabb.magasság, "cm")