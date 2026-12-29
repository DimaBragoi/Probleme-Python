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


"""
t=(5) #int
a=(5,) #tuplu , transforma in tuplu
"""
print("\n")
lista=[1,2,3,4,5]
print(type(lista))
t=tuple(lista)
print(type(t))


t=(1,2,3,4,5)
#slicing-extragerea mai multor elemente
print(t[1:4])
print(t[:3])
print(t[2:])
print(t[::2])
print(t[2::2])

#nu putem modifica elementele
#nu putem aduaga DIRECT elementele - creeam un tuplu nou prin concatenare
t=t+(40,)
print(t)

note=("Marcel",[7,9])
note[1].append(10)
print(note)
#count - numara numarul de elemente din tuplu
print(t.count(5))
#index() - gaseste pozitia primei aparitii
print(t.index(5))
#functii integrate - len, sum, max, min, sorted, in, not in

elev="Marcel", 17, 9.5
nume, varsta, media=elev
print(f"Elevul {nume} are varsta de {varsta} si are media {media}")

elev, *e="Marcel", 17, 9.5
print(e)

elevi=[
    ("Marcel", 9.0),
    ("Ioana", 7.8),
    ("Andrei", 8.0)
]   
suma=0
for nume,nota in elevi:
    print(f"Elevul {nume} si nota {nota}")
    suma+=nota
media=suma/len(elevi)
print(f"Media notelor elevilor este {media}")
