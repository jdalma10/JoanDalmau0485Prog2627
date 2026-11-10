llista = []
total = 0
cont = 0

while True:
    num = int(input("posa un num; "))
    if num == 0:
        break
    total += num
    cont +=1
    llista.append(num)

print (f"la suma de todos ellos es {total}")
print (f"los números son {llista}")
print (f"la cantidad de numeros introducidos es {cont}")