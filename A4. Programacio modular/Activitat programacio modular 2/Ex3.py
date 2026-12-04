credencials = ["anna-1234", "joan-abcd", "maria-qwerty"]

# Demanar credencials
def demanarCredencials():
    user = input("User")
    pwd = input("Password")
    return user, pwd

# Validar
def validar(user,passw):
    for userPass in credencials:   #"anna-1234"
        parella = userPass.split("-")
        if parella[0] ==  user and parella[1] == passw:
            return True
    return False     

validar(1,1)

#Confirmar
intents = 0
while intents < 3:
    #validar
    usuari, password = demanarCredencials()

    if validar(usuari,password):
        print("Accés concedit")
        break
    else:
        intents+=1 

if intents == 3:
    print("Accés denegat")


