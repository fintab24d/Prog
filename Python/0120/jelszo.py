jelszo=input("Jelszó:")
kicsi=False
nagy=False
szam=False
spec=False

for karakter in jelszo:
    if (karakter.islower()):
        kicsi=True
    if (karakter.isupper()):
        nagy=True
    if (karakter.isdigit()):
        szam=True
    if (not karakter.isalnum()):
        spec=True

if (len(jelszo)<8):
    print=("Túl rövid a jelszó!")
elif (kicsi and nagy and szam and spec):
    print("Erős a jelszó!")
else:
    print("Nem erős a jelszó!")