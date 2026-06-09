kor=input("Nagykorú vagy e:")
ujkor=kor.lower()

while(ujkor!="igen" and ujkor!="nem" and ujkor!="i" and ujkor!="n"):
    print("Helytelen válasz!")
    kor=input("Nagykorú vagy e:")
    ujkor=kor.lower()

if (ujkor=="igen") or (ujkor[0]=='i'):
    print("Nagykorú vagy!")
else:
    print("Kiskorú vagy!")