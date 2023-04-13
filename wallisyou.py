#Jeu Wall is you
from random import randint

l1gne = 6
colonne = 6
largeur_case = 95
police = "Georgia"

easter_egg_bool = False

def easter_egg_1():
    global image_dragon,image_chevalier,image_dragon_mort,image_chevalier_mort,dimension_dragon,dimension_chevalier
    if easter_egg_bool == False:
        image_dragon = "Dragon_s.png"
        image_chevalier = "Knight_s.png"
        image_dragon_mort = "Dead_Dragon_s.png"
        image_chevalier_mort = "Dead_Knight_s.png"
        dimension_dragon = (45,45) #(largeur,hauteur)
        dimension_chevalier = (35,45)
    else:
        image_dragon = "dragon_easter_egg.png"
        image_chevalier = "Knight_s_2.png"
        image_dragon_mort = "dragon_easter_egg_b&w.png"
        image_chevalier_mort = "Dead_Knight_s_2.png"
        dimension_dragon = (80,80)
        dimension_chevalier = (50,50)

easter_egg_1()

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

def charger_fichier_donjon(fichier):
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
            if piece == '\n':
                continue
            if piece not in caractere_piece: #Si le caractère n'est pas une pièce de donjon, on ignore le reste du fichier
                break
        donjon.append(rangee)
    return donjon

def charger_fichier_personnage(fichier):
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
                    personnage['position'] = [int(coordX),int(coordY)]
                    personnage['niveau'] = 1
                    personnage['État'] = 'vivant'
                    personnages['aventurier'] = personnage
                else:
                    coord_ou_niveau = 'niveau'
            elif piece in entier and coord_ou_niveau == 'niveau':
                niveau = piece
                coord_ou_niveau = 'x'
                personnage['position'] = [int(coordX),int(coordY)]
                personnage['niveau'] = int(niveau)
                personnage['État'] = 'vivant'
                personnages['dragon'+str(nb_dragon)] = personnage

    return personnages

#print(charger("map_test.txt"))
#donjon = charger_fichier_donjon(charger("map_test.txt"))
#personnages = charger_fichier_personnage(charger("map_test.txt"))
#print(donjon)
#print(personnages)

#Création de l'interface graphique du jeu#
from fltk import rectangle, cree_fenetre, ferme_fenetre, mise_a_jour, ligne,cercle,\
                 donne_ev, type_ev, abscisse, ordonnee, image,texte,efface,efface_tout,touche,attend_ev
from math import sqrt

x0, y0 = 100, 100
dx, dy = 100, 100

#Afficher le donjon et les personnages dans l'interface graphique

def charger_donjon(donjon):
    """Créer un dictionnaire des coordonnées de la grille du donjon"""
    grille_coord = {}
    i = 0
    while i < len(donjon):
        j = 0
        while j < len(donjon[i]):
            grille_coord[((x0+j*dx)-50,(y0+(i%l1gne)*dy)-50)] = None
            j += 1
        i += 1
    """
    grille = {}
    for i in range(ligne*colonne):
        grille[i] = None
    #print(grille2)"""

    return grille_coord #renvoie le dictionnaire des coordonnées de la grille

def charger_donjon2(donjon):
    """Attribue à chaque coordonnées de la grille une pièce du donjon contenue dans le fichier"""
    grille_coord = charger_donjon(donjon)
    tmp = []
    for rangee in donjon:
        for piece in rangee:
            tmp.append(piece)

    for i in grille_coord:
        grille_coord[i] = tmp.pop(0)
    
    return grille_coord #renvoie le dictionnaire des coordonnées de la grille avec les pièces du donjon

def afficher_donjon(struc_donjon):
    """Affiche le donjon dans l'interface graphique avec le résultat de la fonction charger_donjon2"""
    for coord in struc_donjon:
        x,y = coord
        if struc_donjon[coord] == ligne_horizontale:
            image(x,y,'ligne_horizontale.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == ligne_verticale:
            image(x,y,'ligne_verticale.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == angle_haut_droite:
            image(x,y,'angle_haut_droite.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == angle_haut_gauche:
            image(x,y,'angle_haut_gauche.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == angle_bas_droite:
            image(x,y,'angle_bas_droite.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == angle_bas_gauche:
            image(x,y,'angle_bas_gauche.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == quadruple:
            image(x,y,'quadruple.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == triple_haut:
            image(x,y,'triple_haut.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == triple_bas:
            image(x,y,'triple_bas.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == triple_droite:
            image(x,y,'triple_droite.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == triple_gauche:
            image(x,y,'triple_gauche.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == bout_haut:
            image(x,y,'bout_haut.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == bout_bas:
            image(x,y,'bout_bas.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == bout_droite:
            image(x,y,'bout_droite.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
        elif struc_donjon[coord] == bout_gauche:
            image(x,y,'bout_gauche.png',largeur=largeur_case,hauteur=largeur_case,tag='donjon')
    texte(50,640, str(page), couleur="black", taille=25, police=police,tag='texte')
    texte(300,630, "Espace pour terminer votre tour", couleur="grey", taille=15, police=police,tag='texte')
    texte(300,650, "R pour recommencer", couleur="grey", taille=15, police=police,tag='texte')
    texte(300,670, "Échap pour quitter", couleur="grey", taille=15, police=police,tag='texte')
        



#Fonction pour débugger et vérifier des trucs
def afficher_dico(dico):
    for cle in dico:
        print(cle,dico[cle])



def afficher_perso(personnages):
    for perso in personnages:
        if perso != 'aventurier':
            if personnages[perso]['État'] == 'vivant':
                image(personnages[perso]['position'][1]*dx+x0+dx/2-100,personnages[perso]['position'][0]*dy+y0+dy/2-100,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            else:
                image(personnages[perso]['position'][1]*dx+x0+dx/2-100,personnages[perso]['position'][0]*dy+y0+dy/2-100,image_dragon_mort,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            texte(personnages[perso]['position'][1]*dx+x0+dx/2-100+10,personnages[perso]['position'][0]*dy+y0+dy/2-100-30, str(personnages[perso]['niveau']), couleur="navy", taille=15, police=police,tag='texte')
        else:
            if personnages['aventurier']['État'] == 'vivant':
                image(personnages[perso]['position'][1]*dx+x0+dx/2-100,personnages[perso]['position'][0]*dy+y0+dy/2-100,image_chevalier,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            else:
                image(personnages[perso]['position'][1]*dx+x0+dx/2-100,personnages[perso]['position'][0]*dy+y0+dy/2-100,image_chevalier_mort,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            texte(605,50, "Niveau du\nchevalier :\n       "+str(personnages[perso]['niveau']), couleur="black", taille=15, police=police,tag='texte')
    
#Afficher les menus du jeu
def image_menu():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    image(350, 330, 'image_menu.png',largeur=700, hauteur=700,ancrage='center', tag='im')
    texte(350,590, "Wall is You", couleur="red", taille=40, police=police,tag='texte')
    rectangle(75,500,225,575,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(75,600,225,675,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(95,510, "Jouer", couleur="navy", taille=30, police=police,tag='texte')
    texte(90,615, "Crédits", couleur="black", taille=27, police=police,tag='texte')

def image_credits():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(270,50, "Crédits", couleur="navy", taille=30, police=police,tag='texte')
    texte(160,100, "Un projet pour la L1", couleur="navy", taille=30, police=police,tag='texte')
    texte(150,200, "Moteur du jeu\nReprésentation interne\nInterface graphique\ncréés par", couleur="black", taille=30, police=police,tag='texte')
    texte(140,425, "NGUYEN Thien-Thanh", couleur="blue", taille=30, police=police,tag='texte')
    texte(150,625, "Échap pour Retour", couleur="grey", taille=30, police=police,tag='texte')

def image_selection_niveau():
    efface_tout()
    image(0,0, 'fond-de-labyrinthe.png',largeur=700, hauteur=700,ancrage='nw', tag='im')
    rectangle(145,25,500,175,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,125,500,275,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,225,500,375,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,325,500,475,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,425,500,575,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,525,500,625,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(175,50, "Règles", couleur="green", taille=30, police=police,tag='texte')
    texte(175,150, "Niveau 1", couleur="black", taille=30, police=police,tag='texte')
    texte(175,250, "Niveau 2", couleur="black", taille=30, police=police,tag='texte')
    texte(175,350, "Niveau 3", couleur="black", taille=30, police=police,tag='texte')
    texte(175,450, "Niveau 4", couleur="black", taille=30, police=police,tag='texte')
    texte(175,550, "Niveau Test", couleur="navy", taille=30, police=police,tag='texte')
    texte(160,640, "Échap pour Retour", couleur="grey", taille=28, police=police,tag='texte')
    if easter_egg_bool == False:
        image(75, 250, image_chevalier,ancrage='center', tag='im')
        image(600, 460, image_dragon,ancrage='center', tag='im')
    else:
        image(75, 250, image_chevalier,largeur=100,hauteur=100,ancrage='center', tag='im')
        image(600, 460, image_dragon,largeur=150,hauteur=150,ancrage='center', tag='im')

def image_regle():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(200,50, "Règles du jeu", couleur="green", taille=40, police=police,tag='texte')
    texte(50,150, "Dans Wall is You,", couleur="black", taille=30, police=police,tag='texte')
    texte(50,200, "Vous jouez le rôle d’un donjon bienveillant devant\naider un aventurier particulièrement stupide à\nterrasser des dragons qui habitent dans ce dit\ndonjon. Vous devez faire pivoter les cases du donjon\nà l'aide d'un clic gauche pour construire le chemin\ndu chevalier vers un dragon. Le chevalier est un\naventurier particulièrement imbu de lui-même et\nn'hésitera pas à aller vers le dragon le plus fort\nmême s'il n'a pas le niveau pour le vaincre. Faites\nattention ! Une fois que vous avez fini votre tour,\nappuyez sur la touche espace, c'est alors le tour du\nchevalier.", couleur="black", taille=20, police=police,tag='texte')
    texte(350,560, "Bonne chance !", couleur="red", taille=30, police=police,tag='texte')
    texte(50,640, "Échap pour Retour", couleur="lightgrey", taille=28, police=police,tag='texte')

def image_victoire():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(220,50, "Victoire !", couleur="green", taille=40, police=police,tag='texte')
    texte(50,150, "Vous avez réussi à vaincre les\ndragons ! Vous avez gagné !", couleur="black", taille=30, police=police,tag='texte')
    texte(50,250, "Appuyez sur une touche pour\ncontinuer", couleur="black", taille=30, police=police,tag='texte')
    image(430, 475, 'coupe.jpg',ancrage='center', tag='im')
    image(270, 475, image_chevalier,largeur=dimension_chevalier[0]*4,hauteur=dimension_chevalier[1]*4,ancrage='center', tag='im')

def image_defaite():
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(40,50, "Défaite ! Vous avez perdu !", couleur="black", taille=40, police=police,tag='texte')
    texte(50,125, "Appuyez sur une touche pour\ncontinuer", couleur="black", taille=30, police=police,tag='texte')
    image(280, 325, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(410, 370, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(430, 475, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(200, 525, image_chevalier_mort,largeur=dimension_chevalier[0]*4,hauteur=dimension_chevalier[1]*4,ancrage='center', tag='im')
    image(180, 570, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')
    image(235, 560, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')
    image(200, 580, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')

def easter_egg():
    global easter_egg_bool
    if easter_egg_bool == False:
        easter_egg_bool = True
        print('Vous avez trouvé l\'easter egg !')
    else:
        easter_egg_bool = False
    easter_egg_1()
    #image(575,550, "dragon_easter_egg.png",largeur=150,hauteur=150,ancrage='center',tag='im')
    #image(60,350, "Knight_s_2.png",largeur=100,hauteur=100,ancrage='center',tag='im')

#Représentation interne du jeu#
def recommencer(chaine):
    """Fonction qui permet de recommencer le niveau"""
    global donjon
    global personnages
    efface_tout()
    if chaine == 'Niveau 1':
        donjon = charger_fichier_donjon(charger("map1.txt"))
        personnages = charger_fichier_personnage(charger("map1.txt"))
    elif chaine == 'Niveau 2':
        donjon = charger_fichier_donjon(charger("map2.txt"))
        personnages = charger_fichier_personnage(charger("map2.txt"))
    elif chaine == 'Niveau 3':
        donjon = charger_fichier_donjon(charger("map3.txt"))
        personnages = charger_fichier_personnage(charger("map3.txt"))
    elif chaine == 'Niveau 4':
        donjon = charger_fichier_donjon(charger("map4.txt"))
        personnages = charger_fichier_personnage(charger("map4.txt"))
    elif chaine == 'Niveau Test':
        donjon = charger_fichier_donjon(charger("map_test.txt"))
        personnages = charger_fichier_personnage(charger("map_test.txt"))
    afficher_donjon(charger_donjon2(donjon))
    afficher_perso(personnages)
    return donjon

def coord_Chev_Drag(donjon):
    """Fonction qui renvoie les coordonnées du chevalier et du dragon le plus fort"""
    if personnages['dragon3']['État'] == 'vivant':
        n = 3
    else:
        if personnages['dragon2']['État'] == 'vivant':
            n = 2
        else:
            n = 1 #n est le nombre de niveau du dragon le plus fort

    #Coordonnées du chevalier et du dragon le plus fort#
    positionChev_Y,positionChev_X = personnages['aventurier']['position'] #Dans la consigne, on a inversé ce qui est habituellement l'axe des X et des Y
    positionDrag_Y,positionDrag_X = personnages['dragon'+str(n)]['position']
    return (positionChev_X,positionChev_Y),(positionDrag_X,positionDrag_Y)
    #print(positionChev_X,positionChev_Y)
    #print(positionDrag_X,positionDrag_Y)
    
"""
def intention(donjon,positionDep,positionArr):
    #Fonction récursive qui calcule le chemin que doit emprunter le chevalier vers le dragon le plus fort
    global chemin #succession de coordonnées des pièces sur le chemin de l'aventurier
    position_depart = positionDep
    position_arrivee = positionArr
    print(chemin)
    chemin.append(positionDep)
    if position_depart == position_arrivee:
        return chemin
    elif connecte(donjon,position_depart,position_arrivee):
        chemin.append(position_arrivee)
        return chemin
    else:
        for i in voisins(donjon,position_depart):
            if connecte(donjon,position_depart,i):
                if i not in chemin:
                    position_depart = i
                    intention(donjon,position_depart,position_arrivee)
        return chemin"""
"""
def intention(donjon,positionDep,positionArr):
    #Fonction récursive qui calcule le chemin que doit emprunter le chevalier vers le dragon le plus fort
    global chemin #succession de coordonnées des pièces sur le chemin de l'aventurier
    chemin.append(positionDep)
    while positionDep != positionArr:
        if connecte(donjon,positionDep,positionArr):
            chemin.append(positionArr)
            return chemin
        else:
            for i in voisins(donjon,positionDep):
                if connecte(donjon,positionDep,i):
                    if i not in chemin:
                        positionDep = i
                        chemin.append(positionDep)
                    else:
                        return None
    print(chemin)
    return chemin
"""

def intention(donjon, position, dragons):
    global visite
    niveau = personnages['dragon1']['niveau']
    if position == personnages['dragon1']['position']:
        return ([position],niveau)
    elif position in visite:
        return None
    visite.append(position)
    for i in voisins(donjon,position):
        if connecte(donjon,position,i):
            if i not in visite:
                chemin = intention(donjon,i,dragons)
                if chemin != None:
                    chemin[0].append(position)
                    return chemin
    if visite != []:
        return ([position]+visite,niveau)
    else:
        return None
    
def savoir_si_connecte(donjon,position1,position2):
    """Fonction qui renvoie True si les deux positions sont connectées, False sinon"""
    if connecte(donjon,position1,position2):
        return True
    else:
        return False
    
def convertir_clic_souris_en_position(x,y):
    """Fonction qui renvoie la position du clic de la souris"""
    return (x//x0,y//y0)
    
def afficher_intention(chemin):
    """Dessine une ligne rouge qui représente le chemin choisi par le chevalier"""
    #cercle(x1, y1, 3, remplissage="red", tag="chemin")
    #ligne(x1, y1, x2, y2, couleur="red", epaisseur=3,tag="chemin")
    for i in chemin:
        if chemin[chemin.index(i)] != None:
            x1,y1 = chemin[chemin.index(i)]
        else:
            return
        cercle(x1*x0+50, y1*y0+50, 1, couleur='red',remplissage="red", tag="chemin")
        if chemin.index(i) != len(chemin)-1 and chemin[chemin.index(i)+1] != None:
            x2,y2 = chemin[chemin.index(i)+1]
            ligne(x1*x0+50, y1*y0+50, x2*x0+50, y2*y0+50, couleur="red", epaisseur=3,tag="chemin")
        else:
            return
        
def deplacer_chevalier(key):
    """Fonction qui permet de déplacer le chevalier en attendant que la fonction intention soit prête"""
    if key == 'Up':
        personnages['aventurier']['position'][0] -= 1
    elif key == 'Down':
        personnages['aventurier']['position'][0] += 1
    elif key == 'Left':
        personnages['aventurier']['position'][1] -= 1
    elif key == 'Right':
        personnages['aventurier']['position'][1] += 1

def rencontre():
    """Fonction qui permet de savoir si le chevalier rencontre un dragon"""
    global personnages
    dragons = []
    for i in personnages:
        if i != 'aventurier':
            dragons.append(i)
    for i in dragons:
        if personnages[i]['position'] == personnages['aventurier']['position'] and personnages[i]['État'] == 'vivant':
            if personnages[i]['niveau'] <= personnages['aventurier']['niveau']:
                personnages[i]['État'] = 'mort'
                personnages['aventurier']['niveau'] += 1
            else:
                personnages['aventurier']['État'] = 'mort'

def gagne_perdu():
    """Fonction qui permet de savoir si le joueur a gagné ou perdu"""
    global personnages
    global page
    if personnages['aventurier']['État'] == 'mort':
        image_defaite()
        attend_ev()
        page = 'menu'
    elif personnages['dragon1']['État'] == 'mort' and personnages['dragon2']['État'] == 'mort' and personnages['dragon3']['État'] == 'mort':
        image_victoire()
        attend_ev()
        page = 'menu'

#Programme principal
fenetre = cree_fenetre( (l1gne+1)*dx, (colonne+1)*dy)
selection_niveau = ['Niveau 1','Niveau 2','Niveau 3','Niveau 4','Niveau Test']
page = 'menu'
donjon = None
position1_clic_droit,position2_clic_droit = None,None
clic = 0
while True:
    ev = donne_ev()
    tev = type_ev(ev)
    if page == 'menu':
        image_menu()
        visite = []
    elif page == 'credits':
        image_credits()
    elif page == 'selection_niveau':
        image_selection_niveau()
    elif page == 'règles':
        image_regle()
    else:
        efface_tout()
        afficher_donjon(charger_donjon2(donjon))
        afficher_perso(personnages)
        gagne_perdu()
        chemin = []
        positionChev,positionDrag = coord_Chev_Drag(donjon)
        intention(donjon,positionChev,positionDrag)
        afficher_intention(visite)
        afficher_perso(personnages)
        rencontre()

    if tev == "Touche" and page in selection_niveau:
        if touche(ev) == 'r':
            donjon = recommencer(page)
            visite = []
            mise_a_jour()
        if touche(ev) == 'space':
            pass #TO DO : faire avancer le chevalier
        if touche(ev) == 'Up':
            deplacer_chevalier('Up')
            mise_a_jour()
        if touche(ev) == 'Down':
            deplacer_chevalier('Down')
            mise_a_jour()
        if touche(ev) == 'Left':
            deplacer_chevalier('Left')
            mise_a_jour()
        if touche(ev) == 'Right':
            deplacer_chevalier('Right')
            mise_a_jour()
        if touche(ev) == 'space':
            pass

    if tev == 'Touche' and page != 'menu':
        print('Appui sur la touche', touche(ev))
        if touche(ev) == 't':
            print(donjon)
        if touche(ev) == 'Escape':
            page = 'menu'
            """
        if touche(ev) == 'g':
            image_victoire()
            attend_ev()
            page = 'menu'
        if touche(ev) == 'p':
            image_defaite()
            attend_ev()
            page = 'menu'
            """
    elif tev == "ClicDroit" and clic == 0:
        x,y = abscisse(ev), ordonnee(ev)
        print("1er clic droit au point", (x,y))
        #image(x,y,'treasure.png',largeur=50,hauteur=50,tag='treasure')
        position1_clic_droit = convertir_clic_souris_en_position(x,y)
        print(donjon[position1_clic_droit[1]][position1_clic_droit[0]])
        clic = 1

    elif tev == "ClicDroit" and clic == 1:
        z,t = abscisse(ev), ordonnee(ev)
        print("2e clic droit au point", (z,t))
        position2_clic_droit = convertir_clic_souris_en_position(z,t)
        print(donjon[position2_clic_droit[1]][position2_clic_droit[0]])
        clic = 0

    elif tev == "ClicGauche" and page in selection_niveau:
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic gauche au point", (x,y))
        if x in range(0,600) and y in range(0,600):
            pivoter(donjon,(x//dx,y//dy))
            afficher_donjon_console(donjon)

    elif tev == "ClicGauche" and page not in selection_niveau:
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic gauche au point", (x,y))
        if page == 'menu':
            if x in range(75,225) and y in range(500,575):
                page = 'selection_niveau'
            elif x in range(75,225) and y in range(600,675):
                page = 'credits'
        elif page == 'selection_niveau':
            if x in range(145,500) and y in range(25,125):
                page = 'règles'
                print(page)
            elif x in range(145,500) and y in range(125,225):
                page = 'Niveau 1'
                print(page)
                donjon = charger_fichier_donjon(charger("map1.txt"))
                personnages = charger_fichier_personnage(charger("map1.txt"))
            elif x in range(145,500) and y in range(225,325):
                page = 'Niveau 2'
                print(page)
                donjon = charger_fichier_donjon(charger("map2.txt"))
                personnages = charger_fichier_personnage(charger("map2.txt"))
            elif x in range(145,500) and y in range(325,425):
                page = 'Niveau 3'
                print(page)
                donjon = charger_fichier_donjon(charger("map3.txt"))
                personnages = charger_fichier_personnage(charger("map3.txt"))
            elif x in range(145,500) and y in range(425,525):
                page = 'Niveau 4'
                print(page)
                donjon = charger_fichier_donjon(charger("map4.txt"))
                personnages = charger_fichier_personnage(charger("map4.txt"))
            elif x in range(145,500) and y in range(525,625):
                page = 'Niveau Test'
                print(page)
                donjon = charger_fichier_donjon(charger("map_test.txt"))
                sauvegarde_donjon_aleatoire = donjon.copy()
                personnages = charger_fichier_personnage(charger("map_test.txt"))
                sauvegarde_personnage_aleatoire = personnages.copy()
            elif (x in range(550,650) and y in range(415,515)) or (x in range(50,150) and y in range(200,300)):
                easter_egg()

    elif tev == 'Quitte':  # on sort de la boucle
        break

    else:  # dans les autres cas, on ne fait rien
        pass

    if savoir_si_connecte(donjon,position1_clic_droit,position2_clic_droit):
        print("C'est connecté")
        position1_clic_droit,position2_clic_droit = None,None

    mise_a_jour()
ferme_fenetre()

from random import randint

#Création des pièces de donjon (bonus) À MODIFIER POUR INCLURE UNE SOLUTION À TOUS LES COUPS
def creation_donjon(l1gne,colonne):
    donjon_aleatoire  = []
    for i in range(l1gne):
        rangee = []
        for j in range(colonne):
            rangee.append(pieces[randint(0,14)])
        donjon_aleatoire.append(rangee)
    return donjon_aleatoire
#afficher_donjon_console(creation_donjon(l1gne,colonne))

#Création des personnages (bonus)
positions = []

position1_x,position1_y = randint(0,l1gne-1),randint(0,colonne-1)
positions.append((position1_x,position1_y))
aventurier = {'position' : (position1_x,position1_y),
                'niveau' : 1}

position2_x,position2_y = randint(0,l1gne-1),randint(0,colonne-1)
while (position2_x,position2_y) in positions:
    position2_x,position2_y = randint(0,l1gne-1),randint(0,colonne-1)
positions.append((position2_x,position2_y))
dragon1 = {'position' : (position2_x,position2_y),
             'niveau' : 1}

position3_x,position3_y = randint(0,l1gne-1),randint(0,colonne-1)
while (position3_x,position3_y) in positions:
    position3_x,position3_y = randint(0,l1gne-1),randint(0,colonne-1)
positions.append((position3_x,position3_y))
dragon2 = {'position' : (position3_x,position3_y),
             'niveau' : 2}

position4_x,position4_y = randint(0,l1gne-1),randint(0,colonne-1)
while (position4_x,position4_y) in positions:
    position4_x,position4_y = randint(0,l1gne-1),randint(0,colonne-1)
dragon3 = {'position' : (position4_x,position4_y),
             'niveau' : 3}

dragons = [dragon1,dragon2,dragon3]

"""
print("aventurier :",aventurier)
print("dragon1 :",dragon1)
print("dragon2 :",dragon2)
print("dragon3 :",dragon3)
"""