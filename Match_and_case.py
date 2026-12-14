zi=int(input("Introdu ziua: "))
match zi:
    case 1:print("Luni")
    case 2:print("Marti")
    case 3:print("Miercuri")
    case 4:print("Joi")
    case 5:print("Vineri")
    case 6:print("Sambata")
    case 7:print("Duminica")
    case _:print("Zi inexistenta")

luna=int(input("Introdu luna: "))
match luna:
    case 12 | 1 | 2:print("Iarna")
    case 3 | 4 | 5:print("Primavara")
    case 6 | 7 | 8:print("Vara")
    case 9 | 10 | 11:print("Toamna")

n=int(input("Introdu n: "))
match n:
    case n if n>0: print("Pozitiv")
    case n if n<0: print("Negativ")
    case _:print("0")