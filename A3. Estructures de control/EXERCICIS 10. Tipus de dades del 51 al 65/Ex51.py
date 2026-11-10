

cadena = input("Posa els numeros separats per comes")
vector = cadena.split(",")


suma = 0

for numero in vector:
    suma += int(numero)

print(suma)