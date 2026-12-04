temperatures = [22.5, 19.0, -100, 25.3, 18.7, -100, 21.0]
temperatures2 = []

def esValida(temperatura):
    if temperatura != -100:
        return True
    else:
        return False
""" 
def demanaTemperatura():
    temp = int(input("Posa la nova temperatura: "))
    if esValida(temp):
        return temp
    else:
        return "Error" """

for temp in temperatures:
    if esValida(temp):
        temperatures2.append(temp)

print(temperatures2)    

""" novaTemp = demanaTemperatura()

if esValida(novaTemp):
    temperatures2.append(temp) """