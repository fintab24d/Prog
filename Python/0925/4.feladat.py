import math

a = float(input("Add meg a deltoid egyik oldalát (a): "))
b = float(input("Add meg a deltoid másik oldalát (b): "))
e = float(input("Add meg a deltoid egyik átlóját (e): "))
f = float(input("Add meg a deltoid másik átlóját (f): "))

K= 2 * (a + b)
T= (e * f) / 2

print("Kerület:", K)
print("Terület:", T)