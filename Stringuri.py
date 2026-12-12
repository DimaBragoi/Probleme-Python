"""
text="PYTHON"
print(text[0:4])# de la pana la
print(text[:2])#primele n carcatere
print(text[::2])#sare peste n caractere
print(text[::-1])#inverseaza stringul

#concatenare
nume=input("Introdu numele: ")
prenume=input("Introdu prenumele: ")
nume_prenume=nume+" "+prenume
print(nume_prenume)

print("_________________"*3)

sir="Python, Java, C++"
print("Java" in sir)#verifica daca este in sir
print("Java" not in sir)#verifica daca nu este in sir

"""

#functii si metode
#len(text)
#text.upper()

"""
text="PYTHON"
print(len(text)) #returneaza lungimea sirului
"""
varsta=20
text="python"
print("Ion are "+ str(varsta)+ " ani")


print(min(text))#minimul din ascii
print(max(text))#maximul din ascii
print(sorted(text))#sorteaza caracterele dupa alfabetul ascii
print(ord(text[0]))#returneaza codul unicod al unui caracter dupa alfabetul ascii
print(chr(65))#returneaza caracterul de pe o pozitie anumita din ascii
print(list(text))#converteste un sir in o lista de caractere
print(text.isalnum())#verifica daca este alfa numeric

print(text.upper())#transforma caracterele in caractere mari
print("PYTHON".lower())#transforma caracterele in caractere mici
print(text.capitalize())#face prima litera mare
print("noi SUNTEM LA LECTIE".capitalize())#face prima litera mare
print("noi suntem la lectie".title())#fiecare prima litera o face mare
print("Noi Suntem La Lectie".swapcase())#schimba casurile la litere
print("PYTHON".casefold())#normalizarea textului pentru comparare


text1="Afara din nou ninge ninge ninge"
"""
print(f"|{text1.strip()}|")
print(f"|{text1.lstrip()}|")
print(f"|{text1.rstrip()}|")
"""

print(text1.find("din"))#pozitia in string
print(text1.count("ninge"))#de cate ori este afisat acelasi cuvant


print("Salut\nCEITI")
print("Salut\tCEITI")
print("Salut\\CEITI")
print('Salut "CEITI"')
print("Salut\rCEITI")
print("Salut\bCEITI")
print("Salut\nCEITI")
print("Salut \u1277 CEITI")
path=r"https://moodle1.ceiti.md/course/view.php?id=3998"
nume="ION"
prenume="VASILE"
print("Salut {} {}".format(nume, prenume))#F-Strings
pret=123.45678
print(f"Pretul este {pret:.2f}")#F-Strings
print("Ana"=="Ana")
print("Ana"!="ana")
print("Ana"<"ana")




