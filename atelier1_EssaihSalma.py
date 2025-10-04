#exercice1

def message_imc(imc : float)-> str :
    if imc < 16.5 :
        return "denutrition ou famine"
    elif imc < 18.5 :
        return "maigreur"
    elif imc < 25 :
        return "corpulence normale "
    elif imc<30 :
        return "surpoids"
    elif imc <35 :
        return "obesite moderee"
    elif imc < 40 :
        return "obesite severe"
    else:
        return "obesite morbide"
   


print(message_imc(14))
print(message_imc(18))
print(message_imc(23))
print(message_imc(29))
print(message_imc(33))
print(message_imc(39))
print(message_imc(55))


#exercice2
def est_bissextile(num: int) -> bool:
    if (num % 4 == 0 and num % 100 != 0) or (num % 400 == 0) :
        return True
    else :
        return False
   


print (est_bissextile(2000))
print (est_bissextile(2004))
print (est_bissextile(2013))
print (est_bissextile(1700))

#exercice 3

import math
def distance (a : tuple , b :tuple) -> float :
    return math.sqrt((b[0]-a[0])**2 + (b[1]-a[1])**2 +(b[2]-a[2])**2)


print(distance((1,5,6),(2,5,4)))
print(distance((3,2,3),(3,4,9)))

#exercice 4
def est_triangle (a :int , b :int ,c : int) -> bool :
    if(a<b+c ) and (b<a+c) and (c<a+b) :
        return True
    else :
        return False


print(est_triangle(1,5,6))
print(est_triangle(3,4,2))

#exercice 5 
def conversion_masse(masse : float, uni_arrivee: str, uni_depart :str)-> str :
    conversion = {
        "mg" : 0.001,
        "g" : 1,
        "kg" : 1000
    }


    valeur_gramme =masse * conversion[uni_depart]


    return valeur_gramme / conversion[uni_arrivee]


print (conversion_masse(23.54,"g","mg"))

#exercice 6

def calculer_mes_imports(mon_revenu : int) -> int:
    impots = 0
    tranche = [
        (0, 11294, 0),
        (11295, 28797, 0.11),
        (28798, 82341, 0.30),
        (82342, 177106, 0.41),
        (177107, float("inf"), 0.45)
    ]
   
    for bas, haut, taux in tranche:
        if mon_revenu > bas:
            taxable = min(mon_revenu, haut) - bas
            impots += taxable * taux
        else:
            break
    return impots






print (calculer_mes_imports(10000))
print (calculer_mes_imports(35600))
print (calculer_mes_imports(75600))
