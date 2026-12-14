#Sarcina 1
"""
secunde=int(input("Introduceti numarul de secunde: "))
print(" ")
ore=secunde//3600
minute=(secunde%3600)//60
secunder=secunde%60
print(f"Ore:{ore}")
print(f"Minute:{minute}")
print(f"Secunde:{secunder}")
"""
#Sarcina 2
nr1=int(input("Introduceti numarul 1: "))
nr2=int(input("Introduceti numarul 2: "))
print((nr1%2==0 and nr2%2!=0) or (nr1%2!=0 and nr2%2==0))

#Sarcina 3
5 == 5#True
#int("12")+3#15
#10/0#impartirea cu zero nu exista si ne da eroare
#text == "Python" #verifica daca in containerul text se afla "Python"
text="Python"
print(text=="Python")