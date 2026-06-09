def osszead(a,b):
    return a+b
def kivonas(a,b):
    return a-b
def szorzas(a,b):
    return a*b
def osztas(a,b):
    if b==0:
        return "0-val nem oszthatsz!"
    else:
        return a/b
def gyok():
    None

szam1=int(input("Szám:"))
szam2=int(input("Második szám:"))
muv=input("Műveleti jel:")

if muv=='+':
    print(osszead(szam1,szam2))
elif muv=='-':
    print(kivonas(szam1,szam2))
elif muv=='*':
    print(szorzas(szam1,szam2))
elif muv=='/':
    print(osztas(szam1,szam2))