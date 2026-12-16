x=1
while x<=5:
    print(f"{x} este pozitiv")
    x+=1

n=0
while n<=10:
    n+=1
    print(n)

x=1
while x<=10:
    if x==4:
        break
    print(x)
    x+=1

"""while True:
    password=input("Introdu parola: ")
    if password=="python1234":
        print("Ati obtinut accesul!")
        break
    print("Parola gresita")"""

x=0
while x<5:
    x+=1
    if x==3:
        continue
    print(x)


n=0
while n<=10:
    n+=1
    if n%2==0:
        continue
    print(n)


n=0
while n<=10:
    n+=1
    if n==2:
        print(n)
else:
    print(n)

x=1
y=5
while x<5 and y>2:
    print(x, y)
    x+=1
    y-=1

x=1
y=5
while x<5 or y>2:
    print(x, y)
    x+=1
    y-=1


finished=False#flag variable
x=0
while not finished:
    x+=1
    print(x)
    if x==3:
        finished=True

n=5
fact=1
while n>0:
    fact*=n
    n-=1
print(fact)