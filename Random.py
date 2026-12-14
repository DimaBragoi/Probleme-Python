import random
secret=random.randint(1,50)
contor=0
for i in range(5):
    print("Esti la incercarea ",i+1)
    nr_utilizator=int(input("Introduceti un numar'1-50':"))
    
    if nr_utilizator==secret:
        print("Ati ghicit numarul!")
        break

    elif nr_utilizator<secret:
        print("Hint: Numarul este prea mic")
        contor+=1
    elif nr_utilizator>secret:
        print("Hint: Numarul este prea mare")
        contor+=1

print(" ")

if contor==5:
    print("Ati esuat si numarul secret este: ",secret)