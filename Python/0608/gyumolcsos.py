import random

def jotermes(termes):
    return termes>=5

gyumolcsfak=["almafa","szilvafa","eperfa","körtefa","barackfa","csereszynefa"]

gyumolcsfak.append("diófa")

osszesen=0
db=0
for fa in gyumolcsfak:
    termes=random.randint(1,10)
    print(fa,"-",termes,"db termés")
    osszesen+=termes
    if jotermes(termes):
        db+=1

print("Összesen",osszesen,"db termés volt a kertben.")
print("Átlagosan",round(osszesen/len(gyumolcsfak)),"db termés volt a fákon")
print("A kertben",db,"db fa volt, ami elegendő (jó) termést hozott.")