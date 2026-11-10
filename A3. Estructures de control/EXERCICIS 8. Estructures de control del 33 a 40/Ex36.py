# 36. Algorisme que determini quina és la primera vocal 
# que trobem en una frase.

frase = input("Frase: ")
trobat = False

for lletra in frase:
    if not trobat:
        if lletra == 'a' or lletra == 'e' or lletra =='i':
            print (lletra)
            trobat = True
    else:
        break

# Implementació amb llistes    
vocals = ['a','e','i','o','u']
for lletra in frase:
    if not trobat:
        if lletra in vocals:
            print (lletra)
            trobat = True
    else:
        break