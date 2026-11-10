# 34. Dissenya un algorisme corresponent a un programa que donada una 
# frase acabada, compti el nombre de caràcters que hi apareixen a 
#   partir de la primera “a”.

contador = 0
aTrobada = False
frase = input("Frase: ")


for lletra in frase:
    if lletra == 'a' or lletra == 'A':
        aTrobada = True

    if aTrobada:
        contador += 1


