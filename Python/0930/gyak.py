import math

szelesseg=float(input("Írd be a szoba szélességét:"))
hosszusag=float(input("Írd be a szoba hosszúságát:"))
parketta=float(input("Hány négyzetméter parketta van egy csomagban?:"))

print(math.ceil(szelesseg*hosszusag*1.1/parketta),"csomag parketta kell a szobába.")