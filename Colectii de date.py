print("Tipuri de date colectii")
#liste=[1,2,3,4] - cand avem mai multe elemente pe care trebuie sa le modificam
#tuplurile=(2,3,4) - cand avem o secventa care trebuie sa ramana fixa
#set={7,8,9} - cand avem nevoie de elemente unice(fara duplicate)
#dict={5 : "Suficient"} - cand dorim sa facem asociere, fiecare cheie cu o valoare

punct=(10,20) #ordonabile, nemodificabile(imutabile), cu duplicate, permite tipuri diferite, indexabil
print(punct[0])

red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)



person=("Ionica", 17, 1.75, True)
for i in range(len(person)):
    print(person[i],end=" ")