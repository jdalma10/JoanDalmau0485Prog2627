# 23. Algorisme que donades les hores setmanals i 
# el preu hora treballades, si aquestes passen de 40 hores les hores extraordinàries
#  es pagaran 1,5 vegades la hora ordinària.

hores_setmanals = int(input("Quines son les hores setmanals treballades: "))
preu_hora = int(input("Quin es el preu hora: "))
hores_extres = 0


if hores_setmanals > 40:
    hores_extres = hores_setmanals - 40
    preu_hores_setmanals = 40 * preu_hora
    salari_extra = hores_extres * (preu_hora * 1.5)
    salari_total = salari_extra + preu_hores_setmanals
else:
    salari_total = hores_setmanals * preu_hora

print(salari_total)