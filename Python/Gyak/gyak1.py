maxpont=int(input("Max pontszám:"))
elertpont=float(input("Elért pontszám:"))
szazalek=(elertpont/maxpont)*100

if szazalek<=39:
    print("1")
elif szazalek<=54:
    print("2")
elif szazalek<=69:
    print("3")
elif szazalek<=84:
    print("4")
else:
    print("5")