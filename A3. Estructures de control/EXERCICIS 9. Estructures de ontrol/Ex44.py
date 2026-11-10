#44. Suposant que hem introduït una cadena per teclat 
# que representa una frase (paraules separades per espais), 
# realitza un programa que compti quantes paraules té.

paraula = 1
frase = input("Frase:")    
while True:
    if len(frase)==0:
        frase = input("Frase:")

# Eliminem espais en blan al principi i al final
frase = frase.strip()

for i in range(len(frase)-1):
    if frase[i] == ' ' and frase[i+1] != ' ':
        paraula += 1

print(paraula)