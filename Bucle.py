                #Parcurgere
n=10
for i in range (2,6,):
    print(i)

print(" ")

                   #Pare
n=10
for i in range (0,11,2):
    print(i)

print(" ")

                  #Descrestere
n=10
for i in range (10,-1,-1):
    print(i)

n=int(input("Introduceti un numar: "))
suma=0
for i in range(1,n+1):
    suma+=i
print(suma)

n=int(input("Introduceti un numar: "))
suma=0
for i in range(0,n):
    suma+=i+1
print(suma)





                                  #Pare
n=int(input("Introduceti un numar: "))

for i in range(n+1):
    if i%2==0:
        print(f"{i} este par")

for i in range(0,n+1,2):
    print(f"{i}", end=" ")

print(" ")
contor=0
for i in range(0,n+1,2):
    contor=contor+1
print(contor)

print(" ")

#Factorial
a=int(input("a="))
fact=1
for i in range(1,a+1):
    fact=fact*i
print(fact)

print(" ")
                       #Break
n=3
for i in range(1,10):
    if i==3:
        break
    else:
        print(i)
print("Sa finisat")

print(" ")

#Continue
n=3
for i in range(1,10):
    if i==3:
        continue
    else:
        print(i)
print("Sa finisat")

#Pass
n=3
for i in range(1,10):
    if i==3:
        break
    else:
        print(i)
print("Sa finisat")