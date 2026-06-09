import random

tipp=str(input("Fej vagy írás?:"))
erme=("fej","iras")


dobas=random.choice(erme)

if dobas == tipp:
    print("Nyertél!")
else:
    print("Vesztettél!")