#35. Dissenya un algorisme corresponent a un 
# programa que donada una frase, determini si té més
#  caràcters “b” que “c”.
contadorB = 0
contadorC = 0
frase = input("Frase: ")

for lletra in frase:
    if lletra == 'b' or lletra == 'B':
        contadorB += 1
    if lletra == 'c' or lletra == 'C':
        contadorC += 1

if contadorB > contadorC:
    print("B guanya")
elif contadorB < contadorC:
    print("C guanya")
else:
    print("empat tècnic")