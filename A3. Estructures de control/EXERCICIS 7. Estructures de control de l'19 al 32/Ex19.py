#19. Dissenya un algorisme corresponent a un programa que donada una sèrie de 5 nombres enters, 
# determini si la seqüència està formada exclusivament per valors positius.

totsPositius = True
for i in range(5):      
    num = int(input(f"Posa el numero {i+1}: "))
    if num < 0:
        totsPositius = False

if totsPositius == True:
    print("positius")
else:
    print("no")
