import math

x1=float(input("Add meg az 1. pont x koordinátáját: "))
y1=float(input("Add meg a 1. pont y koordinátáját: "))
x2=float(input("Add meg az 2. pont x koordinátáját: "))
y2=float(input("Add meg az 2. pont y koordinátáját: "))

tavolsag=math.sqrt((x2-x1)**2+(y2-y1)**2)

print(tavolsag)