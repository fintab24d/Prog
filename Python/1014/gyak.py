homerseklet=float(input("Víz hőmérséklete (Celsius): "))
if homerseklet<=0:
    print("A víz szilárd.")
elif homerseklet>0 and homerseklet<100:
    print("A víz folyékony.")    
else:
    print("A víz légnemű.")