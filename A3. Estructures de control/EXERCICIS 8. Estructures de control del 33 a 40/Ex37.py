# 37. Algorisme que compti el nombre de "LA" dins una seqüència de caràcters.
contador = 0
frase = input("Frase: ")

for i in range(len(frase)-1):
    if frase[i] == "L" and frase[i+1] == 'A':
            contador += 1
print(contador)