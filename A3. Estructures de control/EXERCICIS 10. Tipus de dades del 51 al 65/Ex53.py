caractersPermesos = ['0','1','2','3','4','5','6','7','8','9','10']
total = 0
aprovats = 0
llista = []


while True:
    num = input("posa la nota: ")
    if num == "":
        break
    else:
        if num in caractersPermesos:
            num = int(num)
            llista.append(num)
        else:
            continue


for num in llista:

    total += 1
    if num >= 5:
        aprovats +=1
   

print (f"Percentatge d'aprovats és  {aprovats/total * 100}")


    
    

