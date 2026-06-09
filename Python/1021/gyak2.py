import math

szam1=float(input("Írj be egy számot!:"))

if szam1 % 3 == 0 and szam1 % 5 == 0:
    print("A szám osztható 3-mal és 5-tel is.")
elif szam1 % 3 == 0:
    print("A szám osztható 3-mal.")
elif szam1 % 5 == 0:
    print("A szám osztható 5-tel.")
else:
    print("A szám nem osztható sem 3-mal, sem 5-tel.")