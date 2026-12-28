jucatori = ["Alex", "Maria", "Dan", "Victor", "Ana"]
punctaje = [850, 1250, 450, 980, 1500]
a=0
for a in range(len(jucatori)):
    print(jucatori[a],"-",punctaje[a])

maxim=max(punctaje)
pozitie=punctaje.index(maxim)
print("\nCastigator:",jucatori[pozitie],"-",maxim,"puncte")
media=sum(punctaje)/len(jucatori)
print("Punctaj mediu:",media)

calificati=[]

for i in range(len(jucatori)):
    if punctaje[i]>=1000:
        calificati.append(jucatori[i])


for i in range(len(jucatori)):
    if jucatori[i] in calificati:
        punctaje[i]+=100


print("\nPunctaje actualizate:")
for i in range(len(jucatori)):
    print(jucatori[i],"-",punctaje[i])