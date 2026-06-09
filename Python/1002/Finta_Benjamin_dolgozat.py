#1, Írj programot, mely beolvassa egy derékszögű háromszög két befogóját,
#és megadja az átfogójának a hosszát! 
#Az átfogót 2 tizedesjeggyel add meg!
'''import math
befogo1=float(input("Írd be az egyik befogó hosszát:"))
befogo2=float(input("Írd be a másik befogó hosszát:"))
atfogo=math.sqrt(befogo1**2+befogo2**2)
print("Az átfogó hossza:",round(atfogo,2))'''

#2, Számold ki mennyi a testtömeg indexed! (2 tizedes jegyig)
'''testsuly=float(input("Írd be a súlyod kg-ban:"))
testmagassag=float(input("Írd be a testmagasságod m-ben:"))
testtomegindex=testsuly/(testmagassag**2)
print("A testtömeg indexed:",round(testtomegindex,2))'''

#3,Szeretnénk a félretett pénzünkket betenni bankba, hogy kamatozzon!
#Kérd be a betett pénzösszeget, mennyi a kamat évente (%-ban) valamint, hogy hány évre szeretnéd lekötni!
#A program számolja ki, mennyi lesz a kamat (megtakarítás)?
'''penzosszeg = float(input("Mennyi pénzt tettél be a bankba?:"))
kamat_evente = float(input("Mennyi a kamat évente ('%'-ban)?:"))
ev = int(input("Hány évre kötötted le a pénzed?:"))
kamat=(penzosszeg*kamat_evente/100*ev)
print("A kamat:",kamat)'''