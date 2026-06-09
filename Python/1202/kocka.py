import random

p1dobas=random.randint(1,6)
p2dobas=random.randint(1,6)
p1db=0
p2db=0
print("Player1 dobása:",p1dobas)
print("Player2 dobása",p2dobas)

while(p1db!=3) or (p2db!=3):
    if(p1dobas>p2dobas):
        print("Player1 dobta a nagyobbat.")
        p1db+=1
        print(p1db,"-",p2db)
    elif(p1dobas<p2dobas):
        print("Player2 dobta a nagyobbat.")
        p2db+=1
        print(p1db,"-",p2db)
    else:
        print("Egyforma dobás.")
        print(p1db,"-",p2db)
    print("Következő kör, üss entert")
    input()
    p1dobas=random.randint(1,6)
    p2dobas=random.randint(1,6)
    print("Player1 dobása:",p1dobas)
    print("Player2 dobása",p2dobas)