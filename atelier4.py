

#exercice 1
from random import randint

def gen_list_random_int(int_nbr=10,int_binf=0,int_bsup=10):#nbre d entier a envoyer,nbre inf, nbre sup
    liste=[]
    for i in range(int_nbr):
        n=randint(int_binf,int_bsup-1)#inf inclus et sup exclus
        liste.append(n)
    return liste

print(gen_list_random_int())
print(gen_list_random_int(7,3,9))

#exercice 2 

from random import sample

def mix_list(list_to_mix):
    """
    Retourne une version mélangée de la liste
    (sans modifier l'originale).
    """
    #sample(liste, n) cela tire n elt au hasard
    #pour notre cas , on sais pas n , mais on a la longueur de la liste
    return sample(list_to_mix, len(list_to_mix)) # tire n elt au hasard 
lst_sorted = [0,1,2,3,4,5,6,7,8,9]
mixed_list = mix_list(lst_sorted)

print("Originale :", lst_sorted)
print("Melangee  :", mixed_list)


#exercice 3
import random
from random import randint
def choose_element_list(list_in_which_to_choose:list):
    
    e1=random.randint(0,len(list_in_which_to_choose)-1)
    return list_in_which_to_choose[e1]

print(choose_element_list([7,8,3,9,8,5,2,1,6]))

#exercice 4

from random import randint

def extract_elements_list(list_in_which_to_choose: list, int_nbr_of_element_to_extract: int) -> list:
    copie = list_in_which_to_choose[:]  # faire une copie pour ne pas modifier l'originale
    list1 = []  # nouvelle liste où on stockera les éléments choisis

    for _ in range(int_nbr_of_element_to_extract):
        i = randint(0, len(copie) - 1)  # index aleatoire correct
        elt = copie.pop(i)              # retirer l’element choisi de la copie
        list1.append(elt)          # l’ajouter dans la sous-liste

    return list1



list_in_which_to_choose = [i for i in range(10)]
print("Liste de départ :", list_in_which_to_choose)
sublist = extract_elements_list(list_in_which_to_choose, 5)
print("Sous-liste extraite :", sublist)
print("Liste de départ après appel :", list_in_which_to_choose)  # doit rester inchangée


#exercice6

def sort_list(lst:list)->list:
    liste_copie=lst.copy()
    n=len(liste_copie)
    for i in range (n):
        min_index=i
        for j in range(i+1,n):

            if(liste_copie[j] <liste_copie[min_index]):
                min_index=j
            
            
        liste_copie[i], liste_copie[min_index] = liste_copie[min_index], liste_copie[i]

    return liste_copie


# Exemple d’utilisation
print(sort_list([5, 3, 8, 1, 4])) 