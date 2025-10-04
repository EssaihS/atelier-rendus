#exercice 1 
#1
def moyenne_dune_lst(ma_liste : list)-> float :

    somme = 0.0
    for i in range(len(ma_liste)):
        somme += i


    if len (ma_liste) == 0 :
        return 0
    else:
        return somme / len(ma_liste)

print(moyenne_dune_lst([8,3,5,4,3,6,2]))


#2

#for i in range
def nb_sup (ma_liste : list , element : int) -> list:
    compteur =0
    for i in range(len(ma_liste)):
        if ma_liste[i] > element:
            compteur+=1

    return compteur


print(nb_sup([3,7,9,5, 4, 7, 8],6))
#for e in liste
def nb_sup (ma_liste : list , element : int) -> int:
    compteur =0
    for e in ma_liste :
        if e > element :
            compteur+=1
    return compteur

print(nb_sup([4,1,3,5,6],3))

#3eme cas while

def nb_sup (ma_liste : list , element : int) -> list:
    compteur = 0
    i = 0
    while i < len(ma_liste):
        if ma_liste[i] > element:
            compteur += 1
        i += 1

    return compteur


print(nb_sup([1,3,5,6],2))

#3
def moy_sup (ma_liste : list, elt : int) -> float :
    somme =0.0
    counter =0
    for e in ma_liste :
        if e > elt :
            counter+=1
            somme += e
    return somme / counter

print(moy_sup([3, 6, 9, 2, 1, 5], 4))

#4
def val_max(lst :list)->float:
    max=0
    for i in range (len(lst)):
        if max<lst[i]:
            max= lst[i]

    return max

print(val_max([1,3,5,8,3,2]))
print(val_max([7,5,1,6]))

#5
def ind_max (lst : list) -> int :
    indice_max =0
    tmp=0

    for i in range (len (lst)) :
        if lst [i] >tmp :
            tmp = lst[i]
            indice_max = i

    return indice_max
print(ind_max([7,5,1,6]))
print(ind_max([2,4,6,8,3]))

#exercice 2 
#1 a
def position (lst : list , elt : int) -> int :
    indice_elt =0

    for i in range (len (lst)) :
        if lst[i] ==elt :
            indice_elt = i
            return indice_elt
    else:
        return -1



print(position([2,3,9,5],7))

#b
def position(lst: list, elt: int) -> int:
    i = 0
    while i < len(lst):
        if lst[i] == elt:
            return i
        i += 1
    else:
        return -1


print(position([2, 3, 9, 5], 7))  # -1
print(position([2, 3, 9, 5], 3))  # 1

#exercice 3
def separer (lst :list)->list:
    
    negatif=[]
    nul=[]
    positif=[]
    
    for i in range (len(lst)) :
        val = lst[i]
        if val <0 :
            negatif.append(val)
        elif val >0 :
            positif.append(val)
        else :
            nul.append(val)
    
    lsep = negatif + nul + positif 
    return lsep


print (separer ([1,-3,4,2,0,7,-5,-8]))


#exercice 4

def itere(n : int) :

    for i in range (1,n+1):
        if i % 3==0 and i % 4==0 :
            print ("fizzBuzz")
        elif i % 3==0 :
            print ("fizz") 
        elif i % 4 ==0 :
            print ("buzz")
    
        else :
            print ("i")
itere(13)

#exercice 5
def rendre_monnaie(somme, valeurs):
    rendu = {}
    reste = somme

    for val in valeurs:
        nb = reste // val   
        if nb > 0:
            rendu[val] = nb
            reste -= nb * val
    
    return rendu



valeurs = [50, 20, 10, 5, 2, 1]  #dispo
print(rendre_monnaie(87, valeurs))

#exercice 6 
def placer (nbrEmplacements : int,objet :list) :
    vit1 = []
    vit2 = []

    for obj in objet :
        if obj not in vit1 and len (vit1) < nbrEmplacements :
            vit1.append(obj)

        elif obj not in vit2 and len (vit2) <nbrEmplacements :
            vit2.append(obj)

        else :
            print("vitrines plein")

    return vit1, vit2

nbrEmplacements = 5
objet = [3,4,1,3,4,7,5,9,4]
result = placer(nbrEmplacements, objet)

print (result)