temperatures = [22.5, 19.0, -100, 25.3, 18.7, -100, 21.0]
temperatures2 = []

def converteix(temperatura):
    if temperatura != -100:
        #calcul C a F 
        fareheit = (temperatura * 1.8) +32
        return fareheit
    else:
        return "Error"



for temp in temperatures:
    novaTemp = converteix(temp)
    temperatures2.append(novaTemp)

print(temperatures2)    
