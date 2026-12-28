cod_secret = ["7", "2", "9", "4"]
incercari=[]

for i in range (3):
    cod=input("Introduceti codul de 4 cifre:")
    if len(cod)!=4 or not cod.isdigit():
        print("\nCodul trebuie sa aiba doar 4 cifre")
        continue
    cod_lista=list(cod)
    incercari.append(cod)

    corecte=0

    for j in range(4):
        if cod_lista[j]==cod_secret[j]:
            corecte+=1
    print("Cifre pe pozitia corecta:",corecte,"din 4")

    if cod_lista==cod_secret:
        print("\nFelicitari ai spart codul!")
        break

    print("\nIncercarea",i+2)
else:
    print("Ai epuizat incercarile!")
    print("Codul secret era:","".join(cod_secret))

print("\nIstoricul incercarilor:",incercari)