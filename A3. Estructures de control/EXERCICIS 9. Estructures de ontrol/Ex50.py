# 50. Introduir una cadena de caràcters i indicar si és un palíndrom. 
# Una paraula palíndrom és aquella que es llegeix igual endavant que 
# enrere.

paraulaReves= ""
cadena = input ("Cadena: ")
palindrom = True

for i in range(len(cadena)//2):
    if cadena[i] != cadena[len(cadena) -1 -i]:
        palindrom = False
        break

print(palindrom)


for lletra in cadena:
    paraulaReves = lletra + paraulaReves


print(paraulaReves==cadena)