inventar=["sabie","scut","potiune"]
capacitate=5

print("Inventar:",inventar)
print("Locuri disponibile:", capacitate-len(inventar))

obiect=input("\nIntroduceti obiectul gasit:")

if len(inventar)<=capacitate and obiect not in inventar:
    inventar.append(obiect)
    print("Obiect adugat cu succes!")
elif obiect in inventar:
    print("Obiectul deja exista in inventar")
else:
    print("Inventarul este plin!")

print("Inventar:",inventar)

obiect=input("\nIntroduceti obiectul de eliminat:")

if obiect in inventar:
    inventar.remove(obiect)
    print("Obiect eliminat cu succes!")
else:
    print("Obiectul nu exista in inventar!")

inventar.sort()

print("\nInventar final:",inventar)
print("Locuri disponibile:",capacitate-len(inventar))
