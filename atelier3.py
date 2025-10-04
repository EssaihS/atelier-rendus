
#exercice1
#1
def full_name(str_arg: str) -> str:
    # Separer nom et prénom
    name = str_arg.split()

    nom, prenom = name[0], name[1]
    nom = nom.upper()         # nom en majuscules
    prenom = prenom.capitalize() # premiere lettre maj

    return nom + " " + prenom


print(full_name("essaih salma"))  

#2

def is_mail(str_arg: str) -> (int,int):
#on verifie si '@' existe si non ca va causer un probleme d erreur
    if "@" not in str_arg:
        return (0,2)
    
    mail=str_arg.split('@')
    corps, domaine=mail[0], mail[1]

    
    if "." not in str_arg :
        return (0,4)
    elif (len(corps)==0 or corps[0]=='.'or corps[-1]=='.'or '..'in corps):
        return (0,1)
    elif (len(domaine)==0 or domaine[0]=='.'or domaine[-1]=='.'or '..'in domaine):
        return (0,3)
    else:
        return (1,1)

print(is_mail("bisgambiglia_paul@univ-corse.fr"))
print(is_mail("@univ-corse.fr"))
print(is_mail("bisgambiglia_paul.fr"))
print(is_mail("bisgambiglia_paul@univ-corsefr"))


#exercice 2

def mots_Nlettres(lst_mot, n):
    return [mot for mot in lst_mot if len(mot) == n]

def commence_par(mot, prefixe):
    return mot.startswith(prefixe)

def finit_par(mot, suffixe):
    return mot.endswith(suffixe)

def finissent_par(lst_mot, suffixe):
    return [mot for mot in lst_mot if mot.endswith(suffixe)]

def commencent_par(lst_mot, prefixe):
    return [mot for mot in lst_mot if mot.startswith(prefixe)]

#version avec for et if
#def liste_mots (lst_mot, prefixe, suffixe, n):
    #return[mot for mot in lst_mot if mot.startswith(prefixe) and mot.endswith(suffixe) and len(mot)==n]


#sans for et if
def liste_mots(lst_mot, prefixe, suffixe, n):
    return list(filter(lambda mot : mot.startswith(prefixe) and mot.endswith(suffixe) and len(mot)==n,lst_mot )) 



lst_mot = ["jouer","bonjour","punir","jour","aurevoir","revoir","pouvoir","cour","abajour","finir","aimer"]

print(mots_Nlettres(lst_mot, 5))
print(commence_par("bonjour","bon"))
print(finit_par("pouvoir","oir"))
print(finissent_par(lst_mot,"oir"))
print(commencent_par(lst_mot,"a"))
print(liste_mots(lst_mot,"j","r",4))


#7
def dictionnaire(fichier):
    with open (fichier, "r", encoding="utf-8") as f :
        mots=[ligne.strip()for ligne in f]
    return mots



#exercice 3
#jeu du pendu

#quest1
def places_lettre(ch : str, mot : str) -> list:
    indices =[]
    for i in range(len(mot)):
        if mot[i]==ch:
            indices.append(i)
    return indices
        

print(places_lettre('b','bonjour'))  
print(places_lettre('a','salut'))  
    

#quest2

def outputStr(mot:str, lpos:list)-> str:
    resultat=[]
    if len(lpos)==0:
        for i in range(len(mot)):
            resultat.append('_') #On parcourt mot et on met '_' pour chaque lettre
    else :
        for i in range(len(mot)):
            if i in lpos: #lettre correspondante a ete trouvee
                resultat.append(mot[i])#on ajoute cette lettre  au resultat
            else:
                resultat.append('_')
                
    return " ".join(resultat) #on met des espaces entre les tirets

print(outputStr('bonjour', []))          # _ _ _ _ _ _ _
print(outputStr('bonjour', [0]))         # b _ _ _ _ _ _
print(outputStr('bonjour', [0,1,4]))     # b o _ _ o _ _
print(outputStr('bon', [0,1,2]))         # b o n
print(outputStr('maman', [1,3]))         # _ a _ a _


#quest3

import random

def runGame():
    lst = ['paris', 'london', 'chicago', 'hawai']
    mot = random.choice(lst)

    # Dessins du pendu
    C5 = "|---]"
    C4 = "| O "
    C3 = "| T "
    C2 = "|/ \\"
    C1 = "|______"
    pendu = ["", C1, C2, C3, C4, C5]

    erreurs = 0
    lettresTrouvees = []

    print("Mot à deviner :", outputStr(mot, lettresTrouvees))

    
    while erreurs < 5 and outputStr(mot, lettresTrouvees).replace(" ", "") != mot:
        ch = input("Tapez une lettre : ")

        pos = places_lettre(ch, mot)
        if pos:  # la lettre est dans le mot
            lettresTrouvees.extend(pos)
            print("Bien joué !")
        else:    # la lettre n'est pas dans le mot
            erreurs += 1
            print("Raté !")
            print("Pendu :", pendu[erreurs])

        # État actuel du mot
        print(outputStr(mot, lettresTrouvees))
        print("Le nombre de coups restants est :", 5 - erreurs)

    # Fin de partie
    if erreurs == 5:
        print("T as perdu, le mot etait :", mot)
    else:
        print("Tu as gagne ")

runGame()


#quest4
def build_list(fileName:str)->list :
    
    mots = []
    
    # Ouverture du fichier en lecture
    file = open(fileName, "r", encoding="utf-8")
    content = file.readlines()
    file.close()
    
    # Traitement ligne par ligne
    for ligne in content:
        # on coupe la ligne si elle contient des tabulations
        parts = ligne.strip().split("\t")
        for part in parts:
            mot = part.strip().lower()
            if mot:  # on évite les chaînes vides
                mots.append(mot)
    
    return mots

#quest5



