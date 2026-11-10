# 26. Calcular les qualificacions d'un grup d'alumnes.
#  La nota final de cada alumne es calcula seguint el criteri:
#  la part pràctica val el 10%; la part de problemes val un 50% 
# i la part teòrica el 40%. Llegirà tres notes de cada alumne fins 
# trobar les tres notes com a 0. Les notes han d'estar entre 1 i 10, 
# si no ho estan, no imprimirà les notes, donarà error i llegirà les 
# d'un altre alumne.ç
alumnes = 0

while True:
    if alumnes > 5:
        break
    pra = int(input(f"notas de practicas: "))
    while (pra > 10 or pra < 0):
        pra = int(input(f"notas de practicas: "))

    pro = int(input(f"notas de problemas: "))
    while (pro > 10 or pro < 0):
        pro = int(input(f"notas de problemas: "))

    teo = int(input(f"notas de teoria: "))
    while (teo > 10 or teo < 0):
         teo = int(input(f"notas de teoria: "))
    alumnes += 1

    

    if pra == 0 and pro == 0 and teo == 0:
        print(f"ERROR")
        continue
        
    else:
        nota = (pra * 0.1) + (pro * 0.5) +(teo * 0.4)
        
    
    print(nota)



