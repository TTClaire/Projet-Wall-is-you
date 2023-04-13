l1gne = 6
colonne = 6
largeur_case = 95
police = "Georgia"

#Structure de données des différentes pièces de donjon : 4 booléens (haut, droite, bas, gauche)
ligne_horizontale = (False,True,False,True)
ligne_verticale = (True,False,True,False)

angle_haut_droite = (True,True,False,False)
angle_haut_gauche = (True,False,False,True)
angle_bas_droite = (False,True,True,False)
angle_bas_gauche = (False,False,True,True)

triple_haut = (True,True,False,True)
triple_droite = (True,True,True,False)
triple_bas = (False,True,True,True)
triple_gauche = (True,False,True,True)

quadruple = (True,True,True,True)

bout_haut = (True,False,False,False)
bout_droite = (False,True,False,False)
bout_bas = (False,False,True,False)
bout_gauche = (False,False,False,True)

#lignes = [ligne_horizontale,ligne_verticale]
#angles = [angle_haut_droite,angle_bas_droite,angle_bas_gauche,angle_haut_gauche]
#triples = [triple_haut,triple_droite,triple_bas,triple_gauche]
#bouts = [bout_haut,bout_droite,bout_bas,bout_gauche]
pieces = [ligne_horizontale,ligne_verticale,angle_haut_droite,angle_bas_droite,angle_bas_gauche,angle_haut_gauche,triple_haut,triple_droite,triple_bas,triple_gauche,bout_haut,bout_droite,bout_bas,bout_gauche,quadruple]


#Fonctions utiles pour la gestion du donjon et la logique interne du jeu

def pivoter(donjon,position):
    """Pivote une pièce du donjon lorsqu'un clique gauche est effectué sur celle-ci"""
    piece = donjon[position[1]][position[0]]
    if piece == ligne_horizontale:
        donjon[position[1]][position[0]] = ligne_verticale
    elif piece == ligne_verticale:
        donjon[position[1]][position[0]] = ligne_horizontale
    elif piece == angle_haut_droite:
        donjon[position[1]][position[0]] = angle_bas_droite
    elif piece == angle_haut_gauche:
        donjon[position[1]][position[0]] = angle_haut_droite
    elif piece == angle_bas_droite:
        donjon[position[1]][position[0]] = angle_bas_gauche
    elif piece == angle_bas_gauche:
        donjon[position[1]][position[0]] = angle_haut_gauche
    elif piece == triple_haut:
        donjon[position[1]][position[0]] = triple_droite
    elif piece == triple_droite:
        donjon[position[1]][position[0]] = triple_bas
    elif piece == triple_bas:
        donjon[position[1]][position[0]] = triple_gauche
    elif piece == triple_gauche:
        donjon[position[1]][position[0]] = triple_haut
    elif piece == bout_haut:
        donjon[position[1]][position[0]] = bout_droite
    elif piece == bout_droite:
        donjon[position[1]][position[0]] = bout_bas
    elif piece == bout_bas:
        donjon[position[1]][position[0]] = bout_gauche
    elif piece == bout_gauche:
        donjon[position[1]][position[0]] = bout_haut

def connecte(donjon,position1,position2):
    """Vérifie si deux pièces sont connectées"""
    if position1 == None or position2 == None:
        return False
    if position1 != None:
        x1,y1 = position1
    if position2 != None:
        x2,y2 = position2
    if x1 not in range(l1gne) or y1 not in range(colonne) or x2 not in range(l1gne) or y2 not in range(colonne):
        return False
    #print(donjon[x1][y1],donjon[x2][y2])
    if x1 == x2:
        if y1 == y2 + 1:
            if donjon[y1][x1][0] == True and donjon[y2][x2][2] == True:
                return True
        elif y1 == y2 - 1:
            if donjon[y1][x1][2] == True and donjon[y2][x2][0] == True:
                return True
    elif y1 == y2:
        if x1 == x2 + 1:
            if donjon[y1][x1][3] == True and donjon[y2][x2][1] == True:
                return True
        elif x1 == x2 - 1:
            if donjon[y1][x1][1] == True and donjon[y2][x2][3] == True:
                return True
    return False
    
def voisins(donjon,position_piece):
    """Renvoie les coordonnées des pièces voisines"""
    if position_piece == None:
        return(None,None,None,None)
    x1,y1 = position_piece
    if x1+1 > len(donjon[0])-1:
        voisin1 = None
    else:
        voisin1 = (x1+1,y1)
    if x1-1 < 0:
        voisin2 = None
    else:
        voisin2 = (x1-1,y1)
    if y1+1 > len(donjon)-1:
        voisin3 = None
    else:
        voisin3 = (x1,y1+1)
    if y1-1 < 0:
        voisin4 = None
    else:
        voisin4 = (x1,y1-1)
    return(voisin4,voisin1,voisin3,voisin2) #renvoie voisins du haut, droite, bas, gauche dans cet ordre

#Création du donjon
donjon1 = [[angle_bas_droite,triple_bas,triple_bas,triple_bas,triple_bas,angle_bas_gauche],
           [triple_droite,triple_haut,triple_haut,triple_haut,triple_haut,triple_gauche],
           [triple_droite,ligne_horizontale,angle_bas_gauche,angle_bas_droite,ligne_horizontale,triple_gauche],
           [triple_droite,ligne_horizontale,triple_gauche,triple_droite,ligne_horizontale,triple_gauche],
           [triple_droite,angle_bas_gauche,triple_droite,triple_gauche,angle_bas_droite,triple_gauche],
           [angle_haut_droite,triple_haut,triple_haut,triple_haut,triple_haut,angle_haut_gauche]]


def afficher_donjon_console(donjon):
    """Affiche le donjon dans la console"""
    dico_piece_ascii = {ligne_horizontale:"═",ligne_verticale:"║",angle_haut_droite:"╚",angle_haut_gauche:"╝",angle_bas_droite:"╔",angle_bas_gauche:"╗",triple_haut:"╩",triple_droite:"╠",triple_bas:"╦",triple_gauche:"╣",quadruple:"╬",bout_haut:"╩",bout_droite:"╠",bout_bas:"╦",bout_gauche:"╣"}
    for ligne in donjon:
        for piece in ligne:
            for i in dico_piece_ascii:
                if piece == i:
                    print(dico_piece_ascii[i],end="")
        print()
afficher_donjon_console(donjon1)

