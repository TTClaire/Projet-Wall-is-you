#Jeu Wall is you

ligne = 6
colonne = 6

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
    piece = donjon[position[0]][position[1]]
    if piece == ligne_horizontale:
        donjon[position[0]][position[1]] = ligne_verticale
    elif piece == ligne_verticale:
        donjon[position[0]][position[1]] = ligne_horizontale
    elif piece == angle_haut_droite:
        donjon[position[0]][position[1]] = angle_bas_droite
    elif piece == angle_haut_gauche:
        donjon[position[0]][position[1]] = angle_haut_droite
    elif piece == angle_bas_droite:
        donjon[position[0]][position[1]] = angle_bas_gauche
    elif piece == angle_bas_gauche:
        donjon[position[0]][position[1]] = angle_haut_gauche
    elif piece == triple_haut:
        donjon[position[0]][position[1]] = triple_droite
    elif piece == triple_droite:
        donjon[position[0]][position[1]] = triple_bas
    elif piece == triple_bas:
        donjon[position[0]][position[1]] = triple_gauche
    elif piece == triple_gauche:
        donjon[position[0]][position[1]] = triple_haut
    elif piece == bout_haut:
        donjon[position[0]][position[1]] = bout_droite
    elif piece == bout_droite:
        donjon[position[0]][position[1]] = bout_bas
    elif piece == bout_bas:
        donjon[position[0]][position[1]] = bout_gauche
    elif piece == bout_gauche:
        donjon[position[0]][position[1]] = bout_haut

def connecte(donjon,position1,position2):
    """Vérifie si deux pièces sont connectées"""
    x1,y1 = position1
    x2,y2 = position2
    if x1 == x2:
        if y1 == y2 + 1:
            if donjon[x1][y1][3] == donjon[x2][y2][1]: #Ici donjon[x1][y1][3] correspond à la porte de gauche de la pièce 1 et donjon[x2][y2][1] à la porte de droite de la pièce 2
                return True
        elif y1 == y2 - 1:
            if donjon[x1][y1][1] == donjon[x2][y2][3]:
                return True
    elif y1 == y2:
        if x1 == x2 + 1:
            if donjon[x1][y1][0] == donjon[x2][y2][2]:
                return True
        if x1 == x2 - 1:
            if donjon[x1][y1][2] == donjon[x2][y2][0]:
                return True
    else:
        return False

#Création du donjon
"""donjon1 = [[angle_bas_droite,triple_bas,triple_bas,triple_bas,triple_bas,angle_bas_gauche],
           [triple_droite,triple_haut,triple_haut,triple_haut,triple_haut,triple_gauche],
           [triple_droite,ligne_horizontale,angle_bas_gauche,angle_bas_droite,ligne_horizontale,triple_gauche],
           [triple_droite,ligne_horizontale,triple_gauche,triple_droite,ligne_horizontale,triple_gauche],
           [triple_droite,angle_bas_gauche,triple_droite,triple_gauche,angle_bas_droite,triple_gauche],
           [angle_haut_droite,triple_haut,triple_haut,triple_haut,triple_haut,angle_haut_gauche]]
"""

def afficher_donjon_console(donjon):
    for ligne in donjon:
        for piece in ligne:
            if piece == ligne_horizontale:
                print("═",end="")
            elif piece == ligne_verticale:
                print("║",end="")
            elif piece == angle_haut_droite:
                print("╚",end="")
            elif piece == angle_haut_gauche:
                print("╝",end="")
            elif piece == angle_bas_droite:
                print("╔",end="")
            elif piece == angle_bas_gauche:
                print("╗",end="")
            elif piece == triple_haut:
                print("╩",end="")
            elif piece == triple_droite:
                print("╠",end="")
            elif piece == triple_bas:
                print("╦",end="")
            elif piece == triple_gauche:
                print("╣",end="")
            elif piece == quadruple:
                print("╬",end="")
            elif piece == bout_haut:
                print("╨",end="")
            elif piece == bout_droite:
                print("╞",end="")
            elif piece == bout_bas:
                print("╥",end="")
            elif piece == bout_gauche:
                print("╡",end="")
        print()
#afficher_donjon_console(donjon1)


#Chargement des donjons et des personnages#
import os

def charger(fichier):
    if os.path.exists(fichier):
        with open(fichier,'r',encoding='utf-8') as file:
            donjon = file.readlines()
        return donjon
    else:
        print("Fichier introuvable")
        return None

def charger_donjon(fichier):
    if fichier == None:
        return None
    caractere_piece = {"═":ligne_horizontale,"║":ligne_verticale,"╚":angle_haut_droite,"╝":angle_haut_gauche,"╔":angle_bas_droite,"╗":angle_bas_gauche,"╩":triple_haut,"╠":triple_droite,"╦":triple_bas,"╣":triple_gauche,"╬":quadruple,"╨":bout_haut,"╞":bout_droite,"╥":bout_bas,"╡":bout_gauche,'\n':None}
    donjon = []
    for ligne in fichier:
        rangee = []
        for piece in ligne:
            if piece == "═":
                rangee.append(ligne_horizontale)
            elif piece == "║":
                rangee.append(ligne_verticale)
            elif piece == "╚":
                rangee.append(angle_haut_droite)
            elif piece == "╝":
                rangee.append(angle_haut_gauche)
            elif piece == "╔":
                rangee.append(angle_bas_droite)
            elif piece == "╗":
                rangee.append(angle_bas_gauche)
            elif piece == "╩":
                rangee.append(triple_haut)
            elif piece == "╠":
                rangee.append(triple_droite)
            elif piece == "╦":
                rangee.append(triple_bas)
            elif piece == "╣":
                rangee.append(triple_gauche)
            elif piece == "╬":
                rangee.append(quadruple)
            elif piece == "╨":
                rangee.append(bout_haut)
            elif piece == "╞":
                rangee.append(bout_droite)
            elif piece == "╥":
                rangee.append(bout_bas)
            elif piece == "╡":
                rangee.append(bout_gauche)
            if piece not in caractere_piece: #Si le caractère n'est pas une pièce de donjon, on ignore le reste du fichier
                break
            else:
                donjon.append(rangee)
    return donjon

def charger_personnage(fichier):
    if fichier == None:
        return None
    caractere_piece = {"═":ligne_horizontale,"║":ligne_verticale,"╚":angle_haut_droite,"╝":angle_haut_gauche,"╔":angle_bas_droite,"╗":angle_bas_gauche,"╩":triple_haut,"╠":triple_droite,"╦":triple_bas,"╣":triple_gauche,"╬":quadruple,"╨":bout_haut,"╞":bout_droite,"╥":bout_bas,"╡":bout_gauche,'\n':None}
    personnages = {}
    aventurier_dragon = 'aventurier'
    nb_dragon = 0
    entier = ['0','1','2','3','4','5','6','7','8','9']
    coord_ou_niveau = 'x'
    for ligne in fichier:
        for piece in ligne:
            if piece in caractere_piece: #On ignore les pièces du donjon en début de fichier
                continue

            elif piece == 'A': #On regarde si le personnage est un aventurier ou un dragon
                personnage = {}
                aventurier_dragon = 'aventurier'
            elif piece == 'D':
                personnage = {}
                nb_dragon += 1
                aventurier_dragon = 'dragon'

            elif piece in entier and coord_ou_niveau == 'x': #On attribue les valeurs aux coordonnées et au niveau des personnages
                coordX = piece
                coord_ou_niveau = 'y'
            elif piece in entier and coord_ou_niveau == 'y':
                coordY = piece
                if aventurier_dragon == 'aventurier':
                    coord_ou_niveau = 'x'
                    personnage['position'] = (int(coordX),int(coordY))
                    personnage['niveau'] = 1
                    personnages['aventurier'] = personnage
                else:
                    coord_ou_niveau = 'niveau'
            elif piece in entier and coord_ou_niveau == 'niveau':
                niveau = piece
                coord_ou_niveau = 'x'
                personnage['position'] = (int(coordX),int(coordY))
                personnage['niveau'] = int(niveau)
                personnages['dragon'+str(nb_dragon)] = personnage

    return personnages
"""
print(charger("map_test.txt"))
donjon1 = charger_donjon(charger("map_test.txt"))
personnages = charger_personnage(charger("map_test.txt"))
print(donjon1)
#print(personnages)

"""


#Création de l'interface graphique du jeu#
from fltk import rectangle, cree_fenetre, ferme_fenetre, mise_a_jour, \
                 donne_ev, type_ev, abscisse, ordonnee, image,texte,efface_tout,touche,attend_ev
from math import sqrt

x0, y0 = 100, 100
dx, dy = 100, 100
fermer_fenetre = False

#Afficher le donjon et les personnages dans l'interface graphique

def remplacer_cle(dico,liste):
    res = {}
    for i in range(len(liste)):
        res[liste[i]] = dico[i]

dico_plateau_position = {}

for i in range(ligne*colonne):
    dico_plateau_position[i] = (x0+(i%colonne)*dx,y0+(i//colonne)*dy)
print(dico_plateau_position)


donjon1 = charger_donjon(charger("map_test.txt"))
print(donjon1)

liste_piece = []
for i in donjon1:
    for j in i:
        liste_piece.append(j)
print(liste_piece)

#dico_final=remplacer_cle(dico_plateau_position,liste_piece)
#print(dico_final)
quit()

"""
nx2 = max(dico_plateau_position.keys()) # donne le dernier points en bas à droite
nx = int(sqrt(nx2))

def coordonnees_souris_to_points( x, y, nx ) :
    Convertit les coordonnées à partir des coordonnées (x,y) de la souris :
    conversion (x,y) graphique -> point
    :param int x: abcisse graphique du point
    :param int y: ordonnée graphique du point
    :return: numéro du point

    i = int(round( (x-x0) / dx ) )
    j = int(round( (y-y0) / dy ) )
    if 0 <= i and i < nx and 0 <= j and j < nx :
        point = j*nx + i
    else :
        point = -1
    print(point)
    return point
"""

"""
def affiche_dico(dico):
    for cle in dico:
        print(cle, dico[cle])

def position_donjon(donjon):
    donjon_en_cours = charger_donjon(charger(donjon))
    dico_donjon = {}
    #personnages = charger_personnage(charger(donjon))
    for rangee in donjon_en_cours:
        for piece in rangee:
            dico_donjon[piece] = (rangee.index(piece),donjon_en_cours.index(rangee))
    return dico_donjon
"""

def affiche_donjon(dico_donjon):
    for piece in dico_donjon:
        if piece == ligne_horizontale:
            ligne_horizontale_image = image(position_pieceX+100,position_pieceY+50,'ligne_horizontale.png',largeur=95, hauteur=95, tag='im')
        elif piece == ligne_verticale:
            ligne_verticale_image = image(position_pieceX+100,position_pieceY+50,'ligne_verticale.png',largeur=95, hauteur=95, tag='im')
        elif piece == angle_haut_droite:
            angle_haut_droite_image = image(position_pieceX+100,position_pieceY+50,'angle_haut_droite.png',largeur=95, hauteur=95, tag='im')
        elif piece == angle_haut_gauche:
            angle_haut_gauche_image = image(position_pieceX+100,position_pieceY+50,'angle_haut_gauche.png',largeur=95, hauteur=95, tag='im')
        elif piece == angle_bas_droite:
            angle_bas_droite_image = image(position_pieceX+100,position_pieceY+50,'angle_bas_droite.png',largeur=95, hauteur=95, tag='im')
        elif piece == angle_bas_gauche:
            angle_bas_gauche_image = image(position_pieceX+100,position_pieceY+50,'angle_bas_gauche.png',largeur=95, hauteur=95, tag='im')
        elif piece == triple_haut:
            triple_haut_image = image(position_pieceX+100,position_pieceY+50,'triple_haut.png',largeur=95, hauteur=95, tag='im')
        elif piece == triple_droite:
            triple_droite_image = image(position_pieceX+100,position_pieceY+50,'triple_droite.png',largeur=95, hauteur=95, tag='im')
        elif piece == triple_bas:
            triple_bas_image = image(position_pieceX+100,position_pieceY+50,'triple_bas.png',largeur=95, hauteur=95, tag='im')
        elif piece == triple_gauche:
            triple_gauche_image = image(position_pieceX+100,position_pieceY+50,'triple_gauche.png',largeur=95, hauteur=95, tag='im')
        elif piece == quadruple:
            quadruple_image = image(position_pieceX+100,position_pieceY+50,'quadruple.png',largeur=95, hauteur=95, tag='im')
        elif piece == bout_haut:
            bout_haut_image = image(position_pieceX+100,position_pieceY+50,'bout_haut.png',largeur=95, hauteur=95, tag='im')
        elif piece == bout_droite:
            bout_droite_image = image(position_pieceX+100,position_pieceY+50,'bout_droite.png',largeur=95, hauteur=95, tag='im')
        elif piece == bout_bas:
            bout_bas_image = image(position_pieceX+100,position_pieceY+50,'bout_bas.png',largeur=95, hauteur=95, tag='im')
        elif piece == bout_gauche:
            bout_gauche_image = image(position_pieceX+100,position_pieceY+50,'bout_gauche.png',largeur=95, hauteur=95, tag='im')

def image_menu():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    image(350, 330, 'image_menu.png',largeur=700, hauteur=700,ancrage='center', tag='im')
    texte(350,590, "Wall is You", couleur="red", taille=40, police='Georgia',tag='texte')
    rectangle(75,500,225,575,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(75,600,225,675,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(95,510, "Jouer", couleur="navy", taille=30, police='Georgia',tag='texte')
    texte(90,615, "Crédits", couleur="black", taille=27, police='Georgia',tag='texte')

def image_credits():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(150,200, "Moteur du jeu\nReprésentation interne\nInterface graphique\ncréés par", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(150,425, "NGUYEN Thien-Thanh", couleur="blue", taille=30, police='Georgia',tag='texte')
    texte(150,625, "Échap pour Retour", couleur="grey", taille=30, police='Georgia',tag='texte')

def image_selection_niveau():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    rectangle(145,25,500,175,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,125,500,275,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,225,500,375,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,325,500,475,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,425,500,520,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(175,50, "Niveau 1", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(175,150, "Niveau 2", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(175,250, "Niveau 3", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(175,350, "Niveau 4", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(175,450, "Niveau Aléatoire", couleur="black", taille=30, police='Georgia',tag='texte')
    texte(160,625, "Échap pour Retour", couleur="grey", taille=30, police='Georgia',tag='texte')

#Programme principal
fenetre = cree_fenetre( (ligne+1)*dx, (colonne+1)*dy)
page = 'menu'
while True:
    ev = donne_ev()
    tev = type_ev(ev)
    if page == 'menu':
        image_menu()
    elif page == 'credits':
        image_credits()
    elif page == 'selection_niveau':
        image_selection_niveau()
    else:
        efface_tout()

    if tev == 'Touche':
        print('Appui sur la touche', touche(ev))
        if touche(ev) == 'Escape':
            page = 'menu'

    elif tev == "ClicDroit":
        print("Clic droit au point", (abscisse(ev), ordonnee(ev)))
        #Pour placer un trésor

    elif tev == "ClicGauche":
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic gauche au point", (x,y))
        if page == 'menu':
            if x in range(75,225) and y in range(500,575):
                page = 'selection_niveau'
            elif x in range(75,225) and y in range(600,675):
                page = 'credits'
        elif page == 'selection_niveau':
            if x in range(145,500) and y in range(25,125):
                page = 'niveau1'
                print(page)
            elif x in range(145,500) and y in range(125,225):
                page = 'niveau2'
                print(page)
            elif x in range(145,500) and y in range(225,325):
                page = 'niveau3'
                print(page)
            elif x in range(145,500) and y in range(325,425):
                page = 'niveau4'
                print(page)
            elif x in range(145,500) and y in range(425,525):
                page = 'niveau_aleatoire'
                print(page)

    elif tev == 'Quitte':  # on sort de la boucle
        break

    else:  # dans les autres cas, on ne fait rien
        pass

    mise_a_jour()
ferme_fenetre()

from random import randint

#Création des pièces de donjon (bonus) À MODIFIER POUR INCLURE UNE SOLUTION À TOUS LES COUPS
def creation_donjon(ligne,colonne):
    donjon_aleatoire  = []
    for i in range(ligne):
        rangee = []
        for j in range(colonne):
            rangee.append(pieces[randint(0,14)])
        donjon_aleatoire.append(rangee)
    return donjon_aleatoire
#afficher_donjon_console(creation_donjon(ligne,colonne))

#Création des personnages (bonus)
positions = []

position1_x,position1_y = randint(0,ligne-1),randint(0,colonne-1)
positions.append((position1_x,position1_y))
aventurier = {'position' : (position1_x,position1_y),
                'niveau' : 1}

position2_x,position2_y = randint(0,ligne-1),randint(0,colonne-1)
while (position2_x,position2_y) in positions:
    position2_x,position2_y = randint(0,ligne-1),randint(0,colonne-1)
positions.append((position2_x,position2_y))
dragon1 = {'position' : (position2_x,position2_y),
             'niveau' : 1}

position3_x,position3_y = randint(0,ligne-1),randint(0,colonne-1)
while (position3_x,position3_y) in positions:
    position3_x,position3_y = randint(0,ligne-1),randint(0,colonne-1)
positions.append((position3_x,position3_y))
dragon2 = {'position' : (position3_x,position3_y),
             'niveau' : 2}

position4_x,position4_y = randint(0,ligne-1),randint(0,colonne-1)
while (position4_x,position4_y) in positions:
    position4_x,position4_y = randint(0,ligne-1),randint(0,colonne-1)
dragon3 = {'position' : (position4_x,position4_y),
             'niveau' : 3}

dragons = [dragon1,dragon2,dragon3]

"""
print("aventurier :",aventurier)
print("dragon1 :",dragon1)
print("dragon2 :",dragon2)
print("dragon3 :",dragon3)
"""