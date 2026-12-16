import random
secret=random.randint(1,50)
ori=0
orim=5
ramas=5
while ori<orim:
    x=int(input("Introduceti un numar de la 1 la 50: "))
    ori+=1
    ramas-=1
    if secret==x:
        print("Ati ghicit numarul!")
        break
    elif x<secret:
        print("x este prea mic")
    else:
        print("x este prea mare")
    print("Incercari ramase ",ramas )
else:
    print("Game over")
    print("Secret era:", secret)

