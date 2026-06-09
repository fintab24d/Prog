evszam=int(input("Adj meg egy évet: "))

if evszam%4==0 and (evszam%100!=0 or evszam%400==0):
    print("Ez az év szökőév")       
else:
    print("Ez az év nem szökőév")    