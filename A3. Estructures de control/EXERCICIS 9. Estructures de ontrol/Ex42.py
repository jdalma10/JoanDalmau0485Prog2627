iguals = True

while True:
    cadena =input ("Introdueix una frase: ")    #hola que tal
    subcadena = input("Introdueix subcadena:")  #hola
    if len(cadena)>=len(subcadena):
        break
                                                
for i in range(len(subcadena)):
    if cadena[i] != subcadena[i]:
        iguals = False
        break

print(iguals)


