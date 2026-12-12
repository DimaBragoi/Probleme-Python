"""import math
a=int(input("a="))
b=int(input("b="))
c=int(input("c="))

if a==0:
    if b!=0:
        print("Solutia este ", -c/b)
        #bx+c=0, bx=-c, x=-c/b
    elif c==0:
        print("Am o infinitate de solutii")
        #bx=0
    else:
        print("Nu exita solutii")
else:
    delta=b**2-4*a*c
    if delta>0:
        x1=(-b-math.sqrt(delta)/(2*a))
        x2=(-b+math.sqrt(delta)/(2*a))
        print(f"Solutiile sunt:x1={x1}, x2={x2}")
    elif delta==0:
        x=-b/(2*a)
        print(f"Solutia este x1 = x2:{x}")
    else:
        print("nu exista solutii")
"""

x=0
if x>5 or x<0:
    print("Conditia este adevarata")
else:
    print("Conditia este falsa")
