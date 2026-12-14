credencials = ["anna-1234", "joan-abcd", "maria-qwerty"]



def menu():
    print('''
        MENU
        -----------
        1. Registrar Usuari
        2. Login
        3. Sortir
        --------

        ''')
    opcio = input("Tria opció: ")
    return opcio

def validar_contrasenya(contrasenya):
    simbols = "!@#$%^&*_-"

    if len(contrasenya) < 8:
        return False

    majuscula = False
    minuscula = False
    digit = False
    simbol = False

    for c in contrasenya:
        if 'A' <= c <= 'Z':
            majuscula = True

        elif 'a' <= c <= 'z':
            minuscula = True

        elif '0' <= c <= '9':
            digit = True

        if c in simbols:
            simbol = True

        #if majuscula == True and minuscula == Trues.....

    return majuscula and minuscula and digit and simbol

def registrar_usuari():
    while True:
        usuari = input("Introdueix el nom d'usuari: ")
        contrasenya1 = input("Introdueix la contrasenya: ")
        contrasenya2 = input("Repetiu la contrasenya: ")

        if contrasenya1 != contrasenya2:
            print("Les contrasenyes no coincideixen. Torna-ho a intentar.")
            continue

        if not validar_contrasenya(contrasenya1):
            print("La contrasenya no compleix els requisits. Torna-ho a intentar.")
            continue

        credencials.append(f"{usuari}-{contrasenya1}")
        print("Usuari registrat correctament!")
        break

def demanarCredencials():
    user = input("User")
    pwd = input("Password")
    return user, pwd

def login(user,passw):
    for userPass in credencials:   #"anna-1234"
        parella = userPass.split("-")
        if parella[0] ==  user and parella[1] == passw:
            return True
    return False     



while True:

    opcio = menu()
   
    if opcio=="1":   # Registrar
        registrar_usuari()    
    elif opcio =="2":   # Login
        intents = 0
        while intents < 3:
            #validar
            usuari, password = demanarCredencials()

            if login(usuari,password):
                print("Accés concedit")
                break
            else:
                intents+=1 

            if intents == 3:
                print("Accés denegat")
                
    elif opcio == "3":
        break
    else:
        print("Opció incorrecta")