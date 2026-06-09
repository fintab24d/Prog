import random

gondolt=random.randint(1,100)

tipp=int(input("1.Tipped:"))
db=1

while(tipp!=gondolt):
    print("Nem talált!")
    if(tipp>gondolt):
        print("Kisebb számra gondoltam!")
    if tipp<gondolt:
        print("Nagyobb számra gondoltam!")
    print(db+1,".Tipped:",end="")
    tipp=int(input())
    db+=1

print("Gratulálok, eltaláltad!",db,"próbálkozásból ")