# 33b. Dissenya un algorisme corresponent a un programa que donada una frase,
#  compti el nombre de caràcters (DIFERENTS QUE ESPAI EN BLANC) que hi apareixen.

frase = input("Frase: ")
contador = 0

# Amb iterador de tipus index, enter
for i in range(len(frase)):
    if frase[i] != ' ':
        contador = contador + 1

contador = 0
# Amb iterador de tipus element
for lletra in frase:
    if lletra != ' ':
        contador = contador + 1

j = 0
contador = 0
# Amb while
while j < len(frase):
    if frase[j] != ' ':
            contador = contador + 1
    j += 1    

# Do while

j = 0
contador = 0
# Amb while
while True:
    if frase[j] != ' ':
            contador = contador + 1
    j += 1 
    if j < len(frase):
        break