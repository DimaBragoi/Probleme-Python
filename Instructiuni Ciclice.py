#if
x=int(input("x="))
if 0<x<11:
    if x==10:
        print(f"Excelent")
    elif x>=7:
        print(f"Foarte bine")
    elif x>=6:
        print(f"Bine")
    elif x>=5:
        print(f"Suficient")
    else:
        print(f"Insuficient")


luna=int(input("Introdu luna: "))
if 0<luna<13:
    if luna==12 or luna==1 or luna==2:
        print(f"{luna} este Iarna")
    elif luna==3 or luna==4 or luna==5:
        print(f"{luna} este Primavara")
    elif luna==6 or luna==7 or luna==8:
        print(f"{luna} este Vara")
    elif luna==9 or luna==10 or luna==11:
        print(f"{luna} este Toamna")
    else:
        print(f"{luna} inexistenta")

print(f"{x} este par") if x%2==0 else print(f"{x} este impar")

nume=input("Intordu numele tau: ")
if nume:
    pass#placeholder
else:
    print("Nume nu exista")


a=int(input())
b=int(input())
c=input("Introdu semn(+, -, *, /, //, **, %)")

if c=="+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="*":
    print(a*b)
elif c=="/":
    if b!=0:
        print(a/b)
    else:
        print("b = 0")
elif c=="**":
    print(a**b)
elif c=="//":
    print(a//b)
elif c=="%":
    print(a%b)
else:
    print("Semn necunoscut!")

