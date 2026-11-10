
for i in range(10):  # range(1,11,2)
    if ( i + 1 ) % 2 == 0:  # if i % 2 == 1:
        print(f"Repetició nº: {i+1}")
  

print("-----------------------")

# Iteració dins dels elements del conjunt, com que cadena es text, l'iterador sera de tipus text
cadena = "Hola"
for lletra in cadena:
    print(lletra)

# Iteració utilitzant la mida del conjunt per accedir als elements per index.
mida = len(cadena)
for i in range(mida):
    print(cadena[i])


lista = [1,2,1]

for i in range(len(lista)):
    print(lista[i]) 


num = int(input("Introdueix un numero. Posa 0 si vols acabar."))
while num != 0:
    print(num)
    num = int(input("Introdueix un numero. Posa 0 si vols acabar."))



for i in range(25): 
    print(i)
    if i == 10:
        break

print(".....")


for num in range(5):
    if num == 2:
        continue
    print(num)
 



num = int(input("Num: "))
while num != 0:
    num = int(input("Num: "))

# do-while
while True:
    num = int(input("Num: "))
    if num == 0:
        break

