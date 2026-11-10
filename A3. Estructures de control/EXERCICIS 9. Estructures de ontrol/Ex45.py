# 45. Si tenim una cadena amb un nom i cognoms, 
# realitzar un programa que mostri les inicials en majúscules.

cadena = input("Posa nom i Cognom")

cadena = cadena.strip()
""" primeraInicial = cadena[0]
for i in range(len(cadena)):
    if cadena[i] == ' ':
        posicio = i+1
        break

segonaIncial = cadena[posicio]

print(primeraInicial + segonaIncial) """


parts = cadena.split()

nom = parts[0]
cognom = parts[1]

print(nom[0]+cognom[0])