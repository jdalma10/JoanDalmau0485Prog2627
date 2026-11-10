#39. Algorisme que llegeixi nombres enters fins trobar 0,
#  i ens mostri el màxim, el mínim i la mitjana de tots ells.
#  Pensa com haurem d'inicialitzar les variables.

contador = 0
suma = 0
num = int(input("Posa num: "))


while num != 0:

    if contador == 0:
        maxim = num
        minim = num
    else:
        if num > maxim:
            maxim = num
        if num < minim:
            minim = num

    contador += 1
    suma += num
    num = int(input("Posa num: "))


print(suma/contador)
print(minim,maxim)