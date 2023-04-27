#Jeu Wall is you

booleen = 'ordi fac' #ordi fac ou autre (pour changer les tailles de texte et d'image)
l1gne = 6
colonne = 6

if booleen == 'ordi fac':
    largeur_case = 88
    police = "Times New Roman"
    taille_texte_regle = 16
    bouton_credit = 25
    titre_du_jeu = 35
    image_menu_taille = 1400
    posX_titre_du_jeu = 30
    posY_titre_du_jeu = 400
    posX2_titre_du_jeu = 32
    posY2_titre_du_jeu = 402
else:
    largeur_case = 95
    police = "Georgia"
    taille_texte_regle = 20
    bouton_credit = 27
    titre_du_jeu = 40
    image_menu_taille = 700
    posX_titre_du_jeu = 349
    posY_titre_du_jeu = 589
    posX2_titre_du_jeu = 350
    posY2_titre_du_jeu = 590

easter_egg_bool = False
liste_tresor = []
clicdroit = False

#Chargement des donjons et des personnages#
import os

def charger(fichier):
    """Charge un fichier texte et renvoie une liste de lignes"""
    if os.path.exists(fichier):
        with open(fichier,'r',encoding='utf-8') as file:
            donjon = file.readlines()
        return donjon
    else:
        print("Fichier introuvable")
        return None

def charger_fichier_donjon(fichier):
    """Charge le donjon en renvoyant une liste de pièces à partir d'une liste 
    de lignes contenant les pièces et les personnages"""
    if fichier == None:
        return None
    donjon = []
    for ligne in fichier:
        rangee = []
        for piece in ligne:
            for i in caractere_piece:
                if piece == i:
                    rangee.append(caractere_piece[i])
                if piece == '\n':
                    continue
                if piece not in caractere_piece: #Si le caractère n'est pas une pièce de donjon, on ignore le reste du fichier
                    break
        donjon.append(rangee)
    return donjon

def charger_fichier_personnage(fichier):
    """Charge les personnages en renvoyant un dictionnaire de personnages 
    à partir d'une liste de lignes contenant les pièces et les personnages"""
    if fichier == None:
        return None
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

def conversion_struc_en_chaine(donjon):
    """Convertit une structure de donjon en chaine de caractères"""
    dico_piece_ascii = {ligne_horizontale:"═",ligne_verticale:"║",angle_haut_droite:"╚",angle_haut_gauche:"╝",angle_bas_droite:"╔",angle_bas_gauche:"╗",triple_haut:"╩",triple_droite:"╠",triple_bas:"╦",triple_gauche:"╣",quadruple:"╬",bout_haut:"╨",bout_droite:"╞",bout_bas:"╥",bout_gauche:"╡"}
    chaine = ""
    for ligne in donjon:
        for piece in ligne:
            for i in dico_piece_ascii:
                if piece == i:
                    chaine += dico_piece_ascii[i]
        chaine += '\n'
    return chaine

def conversion_dict_en_chaine(personnages):
    """Convertit un dictionnaire de personnages en chaine de caractères"""
    chaine = ""
    for i in personnages:
        if i == 'aventurier':
            chaine += 'A'
        else:
            chaine += 'D'
        chaine += str(personnages[i]['position'][0])
        chaine += str(personnages[i]['position'][1])
        if i != 'aventurier':
            chaine += str(personnages[i]['niveau'])
        chaine += '\n'
    return chaine

def ecrire_fichier(fichier,donjon_chaine,personnages_chaine):
    """Ecrit dans un fichier texte les chaines de caractères du donjon et des personnages"""
    if os.path.exists(fichier):
        with open(fichier,'w',encoding='utf-8') as file:
            file.write(donjon_chaine)
            file.write(personnages_chaine)

#Structure de données des différentes pièces de donjon : 4 booléens (haut, droite, bas, gauche) - True : ouvert - False : fermé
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

lignes = [ligne_horizontale,ligne_verticale]
angles = [angle_haut_droite,angle_bas_droite,angle_bas_gauche,angle_haut_gauche]
triples = [triple_haut,triple_droite,triple_bas,triple_gauche]
bouts = [bout_haut,bout_droite,bout_bas,bout_gauche]
pieces = [ligne_horizontale,ligne_verticale,angle_haut_droite,angle_bas_droite,angle_bas_gauche,angle_haut_gauche,triple_haut,triple_droite,triple_bas,triple_gauche,bout_haut,bout_droite,bout_bas,bout_gauche,quadruple]

caractere_piece = {"═":ligne_horizontale,"║":ligne_verticale,"╚":angle_haut_droite,"╝":angle_haut_gauche,"╔":angle_bas_droite,"╗":angle_bas_gauche,"╩":triple_haut,"╠":triple_droite,"╦":triple_bas,"╣":triple_gauche,"╬":quadruple,"╨":bout_haut,"╞":bout_droite,"╥":bout_bas,"╡":bout_gauche,'\n':None}

#Exemple de donjon, le fichier : 'map_test.txt' en attendant que la partie chargement et gestion des fichier soit faite
donjon1 = [[angle_bas_droite,triple_bas,triple_bas,triple_bas,triple_bas,angle_bas_gauche],
           [triple_droite,triple_haut,triple_haut,triple_haut,triple_haut,triple_gauche],
           [triple_droite,ligne_horizontale,angle_bas_gauche,angle_bas_droite,ligne_horizontale,triple_gauche],
           [triple_droite,ligne_horizontale,triple_gauche,triple_droite,ligne_horizontale,triple_gauche],
           [triple_droite,angle_bas_gauche,triple_droite,triple_gauche,angle_bas_droite,triple_gauche],
           [angle_haut_droite,triple_haut,triple_haut,triple_haut,triple_haut,angle_haut_gauche]]


#Fonctions utiles pour la gestion du donjon et la logique interne du jeu

def pivoter(donjon,position):
    """Pivote une pièce du donjon à l'endroit indiqué par position"""
    piece = donjon[position[1]][position[0]]
    if piece in lignes:
        donjon[position[1]][position[0]] = lignes[(lignes.index(piece)+1)%2]
    elif piece in angles:
        donjon[position[1]][position[0]] = angles[(angles.index(piece)+1)%4]
    elif piece in triples:
        donjon[position[1]][position[0]] = triples[(triples.index(piece)+1)%4]
    elif piece in bouts:
        donjon[position[1]][position[0]] = bouts[(bouts.index(piece)+1)%4]

def connecte(donjon,position1,position2):
    """Vérifie si deux pièces sont connectées"""
    if position1 == None or position2 == None:
        return False
    if position1 != None:
        y1,x1 = position1
    if position2 != None:
        y2,x2 = position2
    if x1 not in range(l1gne) or y1 not in range(colonne) or x2 not in range(l1gne) or y2 not in range(colonne):
        return False
    if x1 == x2: #Si les deux pièces sont sur la même colonne
        if y1 == y2 + 1:
            if donjon[y1][x1][0] == True and donjon[y2][x2][2] == True: #Si la pièce 1 est connectée au haut et que la pièce 2 est connectée au bas
                return True
        elif y1 == y2 - 1:
            if donjon[y1][x1][2] == True and donjon[y2][x2][0] == True: #Si la pièce 1 est connectée au bas et que la pièce 2 est connectée au haut
                return True
    elif y1 == y2: #Si les deux pièces sont sur la même ligne
        if x1 == x2 + 1:
            if donjon[y1][x1][3] == True and donjon[y2][x2][1] == True: #Si la pièce 1 est connectée à gauche et que la pièce 2 est connectée à droite
                return True
        elif x1 == x2 - 1:
            if donjon[y1][x1][1] == True and donjon[y2][x2][3] == True: #Si la pièce 1 est connectée à droite et que la pièce 2 est connectée à gauche
                return True
    return False

def savoir_si_connecte(donjon,position1,position2):
    """Fonction qui renvoie True si les deux positions sont connectées, False sinon"""
    if connecte(donjon,position1,position2):
        return True
    else:
        return False
    
def voisins(donjon,position_piece):
    """Renvoie les coordonnées des pièces voisines"""
    if position_piece == None:
        return(None,None,None,None)
    x1,y1 = position_piece
    if x1+1 > len(donjon[0])-1: #Si la pièce est en dehors du donjon, on renvoie None
        voisin1 = None
    else:
        voisin1 = [x1+1,y1]
    if x1-1 < 0:
        voisin2 = None
    else:
        voisin2 = [x1-1,y1]
    if y1+1 > len(donjon)-1:
        voisin3 = None
    else:
        voisin3 = [x1,y1+1]
    if y1-1 < 0:
        voisin4 = None
    else:
        voisin4 = [x1,y1-1]
    return(voisin2,voisin3,voisin1,voisin4) #renvoie voisins du haut, droite, bas, gauche dans cet ordre

def afficher_donjon_console(donjon):
    """Affiche le donjon dans la console"""
    dico_piece_ascii = {ligne_horizontale:"═",ligne_verticale:"║",angle_haut_droite:"╚",angle_haut_gauche:"╝",angle_bas_droite:"╔",angle_bas_gauche:"╗",triple_haut:"╩",triple_droite:"╠",triple_bas:"╦",triple_gauche:"╣",quadruple:"╬",bout_haut:"╨",bout_droite:"╞",bout_bas:"╥",bout_gauche:"╡"}
    for ligne in donjon:
        for piece in ligne:
            for i in dico_piece_ascii:
                if piece == i:
                    print(dico_piece_ascii[i],end="")
        print()
#afficher_donjon_console(donjon1)


def easter_egg_1():
    """Fonction changeant l'apparence du dragon, du chevalier et du trésor 
    en fonction de la variable easter_egg_bool"""
    global image_dragon,image_chevalier,image_dragon_mort,image_chevalier_mort,dimension_dragon,dimension_chevalier,image_tresor,dimension_tresor,image_tresor_ouvert
    if easter_egg_bool == False:
        image_dragon = "Dragon_s.png"
        image_chevalier = "Knight_s.png"
        image_dragon_mort = "Dead_Dragon_s.png"
        image_chevalier_mort = "Dead_Knight_s.png"
        dimension_dragon = (45,45) #(largeur,hauteur)
        dimension_chevalier = (35,45)
        image_tresor = "treasure.png"
        image_tresor_ouvert = "open_treasure.png"
        dimension_tresor = (50,50)
    else:
        image_dragon = "dragon_easter_egg.png"
        image_chevalier = "Knight_s_2.png"
        image_dragon_mort = "dragon_easter_egg_b&w.png"
        image_chevalier_mort = "Dead_Knight_s_2.png"
        dimension_dragon = (80,80)
        dimension_chevalier = (50,50)
        image_tresor = "treasure2.png"
        image_tresor_ouvert = "open_treasure2.png"
        dimension_tresor = (40,40)

def easter_egg():
    """Fonction qui active l'easter egg"""
    global easter_egg_bool
    if easter_egg_bool == False:
        easter_egg_bool = True
        print('Vous avez trouvé l\'easter egg !')
    else:
        easter_egg_bool = False
    easter_egg_1()
    #image(575,550, "dragon_easter_egg.png",largeur=150,hauteur=150,ancrage='center',tag='im')
    #image(60,350, "Knight_s_2.png",largeur=100,hauteur=100,ancrage='center',tag='im')

#print(charger("map_test.txt"))
#donjon = charger_fichier_donjon(charger("map_test.txt"))
#personnages = charger_fichier_personnage(charger("map_test.txt"))
#print(donjon)
#print(personnages)


#Création de l'interface graphique du jeu#
from fltk import rectangle, cree_fenetre, ferme_fenetre, mise_a_jour, ligne,cercle,attente,redimensionne_fenetre,\
                 donne_ev, type_ev, abscisse, ordonnee, image,texte,efface,efface_tout,touche,attend_ev

x0, y0 = 100, 100
dx, dy = 100, 100

#Afficher le donjon et les personnages dans l'interface graphique

def charger_grille_coord(donjon):
    """Créer un dictionnaire des coordonnées de la grille du donjon"""
    grille_coord = {}
    i = 0
    while i < len(donjon):
        j = 0
        while j < len(donjon[i]):
            grille_coord[((x0+j*dx)-50,(y0+(i%l1gne)*dy)-50)] = None
            j += 1
        i += 1
    return grille_coord #renvoie le dictionnaire des coordonnées de la grille

def charger_donjon(donjon):
    """Attribue à chaque coordonnées de la grille une pièce du donjon contenue dans le fichier"""
    grille_coord = charger_grille_coord(donjon)
    tmp = []
    for rangee in donjon:
        for piece in rangee:
            tmp.append(piece)

    for i in grille_coord:
        grille_coord[i] = tmp.pop(0)
    
    return grille_coord #renvoie le dictionnaire des coordonnées de la grille avec les pièces du donjon

def afficher_donjon(struc_donjon):
    """Affiche le donjon dans l'interface graphique avec le résultat de la fonction charger_donjon"""
    dico_image = {ligne_horizontale:'ligne_horizontale.png',ligne_verticale:'ligne_verticale.png',angle_haut_droite:'angle_haut_droite.png',angle_haut_gauche:'angle_haut_gauche.png',angle_bas_droite:'angle_bas_droite.png',angle_bas_gauche:'angle_bas_gauche.png',triple_haut:'triple_haut.png',triple_droite:'triple_droite.png',triple_bas:'triple_bas.png',triple_gauche:'triple_gauche.png',quadruple:'quadruple.png',bout_haut:'bout_haut.png',bout_droite:'bout_droite.png',bout_bas:'bout_bas.png',bout_gauche:'bout_gauche.png'}
    for coord in struc_donjon:
        x,y = coord
        for i in dico_image:
            if struc_donjon[coord] == i:
                image(x,y,dico_image[i],largeur=largeur_case,hauteur=largeur_case,tag='donjon')
    if colonne >= 5:
        texte(5,(l1gne+1)*100-60, str(page), couleur="black", taille=25, police=police,tag='texte')
        texte((colonne+1)*100//2,(l1gne+1)*100-80, "Espace pour terminer votre tour\nR pour recommencer\nÉchap pour quitter", couleur="grey", taille=15, police=police,tag='texte')
    else:
        texte(5,(l1gne+1)*100-60, str(page), couleur="black", taille=15, police=police,tag='texte')
        texte((colonne+1)*100//2,(l1gne+1)*100-80, "Espace pour terminer\nvotre tour\nR pour recommencer\nÉchap pour quitter", couleur="grey", taille=10, police=police,tag='texte')

def afficher_donjon_maker(struc_donjon):
    """Affiche le donjon de taille spéciale dans l'interface graphique avec le résultat de la fonction charger_donjon2"""
    dico_image = {ligne_horizontale:'ligne_horizontale.png',ligne_verticale:'ligne_verticale.png',angle_haut_droite:'angle_haut_droite.png',angle_haut_gauche:'angle_haut_gauche.png',angle_bas_droite:'angle_bas_droite.png',angle_bas_gauche:'angle_bas_gauche.png',triple_haut:'triple_haut.png',triple_droite:'triple_droite.png',triple_bas:'triple_bas.png',triple_gauche:'triple_gauche.png',quadruple:'quadruple.png',bout_haut:'bout_haut.png',bout_droite:'bout_droite.png',bout_bas:'bout_bas.png',bout_gauche:'bout_gauche.png'}
    for coord in struc_donjon:
        x,y = coord
        for i in dico_image:
            if struc_donjon[coord] == i:
                image(x*(6/colonne),y*(6/l1gne),dico_image[i],largeur=600//colonne-5,hauteur=600//l1gne-5,tag='donjon')

def afficher_perso_maker(personnages):
    """Affiche les personnages dans l'interface graphique dans l'éditeur de donjon"""
    caseX = 600//colonne
    caseY = 600//l1gne
    for perso in personnages:
        if perso != 'aventurier' and perso != 'trésor':
            if personnages[perso]['État'] == 'vivant' and personnages[perso]['position'] != [None,None]:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            else:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_dragon_mort,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            texte(personnages[perso]['position'][1]*caseX+caseX/2+10,personnages[perso]['position'][0]*caseY+caseY/2-30, str(personnages[perso]['niveau']), couleur="navy", taille=15, police=police,tag='texte')
        elif perso == 'aventurier' and personnages[perso]['position'] != [None,None]:
            if personnages['aventurier']['État'] == 'vivant':
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_chevalier,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            else:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_chevalier_mort,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')

def afficher_perso(personnages):
    """Affiche les personnages dans l'interface graphique"""
    if liste_tresor == []:
        texte((colonne+1)*100-95,120, "Nombre\nde trésor\nrestant :\n       1", couleur="black", taille=15, police=police,tag='texte')
    else:
        texte((colonne+1)*100-95,120, "Nombre\nde trésor\nrestant :\n       0", couleur="black", taille=15, police=police,tag='texte')

    caseX,caseY = 100,100

    for perso in personnages:
        if perso != 'aventurier' and perso != 'trésor':
            if personnages[perso]['État'] == 'vivant' and personnages[perso]['position'] != [None,None]:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            else:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_dragon_mort,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='persoD')
            texte(personnages[perso]['position'][1]*caseX+caseX/2+10,personnages[perso]['position'][0]*caseY+caseY/2-30, str(personnages[perso]['niveau']), couleur="navy", taille=15, police=police,tag='texte')
        elif perso == 'aventurier' and personnages[perso]['position'] != [None,None]:
            if personnages['aventurier']['État'] == 'vivant':
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_chevalier,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            else:
                image(personnages[perso]['position'][1]*caseX+caseX/2,personnages[perso]['position'][0]*caseY+caseY/2,image_chevalier_mort,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            texte((colonne+1)*100-95,20, "Niveau du\nchevalier :\n       "+str(personnages[perso]['niveau']), couleur="black", taille=15, police=police,tag='texte')
        elif perso == 'trésor' and personnages[perso]['position'] != [None,None]:
            if personnages[perso]['État'] == 'vivant' and personnages[perso]['position'] != [None,None]:
                image(personnages[perso]['position'][0]*caseX+caseX/2,personnages[perso]['position'][1]*caseY+caseY/2,image_tresor,largeur=dimension_tresor[0],hauteur=dimension_tresor[1],tag='trésor')
            elif  personnages[perso]['État'] == 'mort' and personnages[perso]['position'] != [None,None]:
                image(personnages[perso]['position'][0]*caseX+caseX/2,personnages[perso]['position'][1]*caseY+caseY/2,image_tresor_ouvert,largeur=dimension_tresor[0],hauteur=dimension_tresor[1],tag='trésor')


#Afficher les menus du jeu
def image_menu():
    """Définit l'image de fond du menu"""
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    image(350, 330, 'image_menu.png',largeur=image_menu_taille, hauteur=image_menu_taille,ancrage='center', tag='im')
    texte(posX_titre_du_jeu,posY_titre_du_jeu, "Wall is You", couleur="darkred", taille=titre_du_jeu, police=police,tag='texte')
    texte(posX2_titre_du_jeu,posY2_titre_du_jeu, "Wall is You", couleur="red", taille=titre_du_jeu, police=police,tag='texte')
    rectangle(75,500,225,575,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(75,600,225,675,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(95,510, "Jouer", couleur="navy", taille=30, police=police,tag='texte')
    texte(90,615, "Crédits", couleur="black", taille=bouton_credit, police=police,tag='texte')

def image_credits():
    """Définit les crédits"""
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(270,50, "Crédits", couleur="navy", taille=30, police=police,tag='texte')
    texte(160,100, "Un projet pour la L1", couleur="navy", taille=30, police=police,tag='texte')
    texte(150,200, "Moteur du jeu\nReprésentation interne\nInterface graphique\ncréés par", couleur="black", taille=30, police=police,tag='texte')
    texte(140,425, "NGUYEN Thien-Thanh", couleur="blue", taille=30, police=police,tag='texte')
    texte(150,625, "Échap pour Retour", couleur="grey", taille=30, police=police,tag='texte')

def image_selection_niveau():
    """Définit l'image de fond du menu de sélection de niveau page 1"""
    efface_tout()
    image(0,0, 'fond-de-labyrinthe.png',largeur=700, hauteur=700,ancrage='nw', tag='im')
    rectangle(145,25,500,175,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,125,500,275,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,225,500,375,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,325,500,475,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,425,500,575,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,525,500,625,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(600,600,670,670,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(610,620, "P.1/2", couleur="black", taille=16, police=police,tag='texte')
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

def image_selection_niveau_2():
    """Définit l'image de fond du menu de sélection de niveau page 2"""
    efface_tout()
    image(0,0, 'fond-de-labyrinthe.png',largeur=700, hauteur=700,ancrage='nw', tag='im')
    rectangle(145,25,500,175,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(145,125,500,225,couleur='black',remplissage='lightgrey',tag='bouton')
    rectangle(600,600,670,670,couleur='black',remplissage='lightgrey',tag='bouton')
    texte(610,620, "P.2/2", couleur="black", taille=16, police=police,tag='texte')
    texte(175,50, "Éditeur de donjon", couleur="red", taille=28, police=police,tag='texte')
    texte(175,150, "Niveau édité", couleur="black", taille=30, police=police,tag='texte')
    texte(160,640, "Échap pour Retour", couleur="grey", taille=28, police=police,tag='texte')
    if easter_egg_bool == False:
        image(75, 250, image_chevalier,ancrage='center', tag='im')
        image(600, 460, image_dragon,ancrage='center', tag='im')
    else:
        image(75, 250, image_chevalier,largeur=100,hauteur=100,ancrage='center', tag='im')
        image(600, 460, image_dragon,largeur=150,hauteur=150,ancrage='center', tag='im')


def image_regle():
    """Définit les règles du jeu"""
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(200,50, "Règles du jeu", couleur="green", taille=40, police=police,tag='texte')
    texte(50,150, "Dans Wall is You,", couleur="black", taille=30, police=police,tag='texte')
    texte(50,200, "Vous jouez le rôle d’un donjon bienveillant devant\naider un aventurier particulièrement stupide à\nterrasser des dragons qui habitent dans ce dit\ndonjon. Vous devez faire pivoter les cases du donjon\nà l'aide d'un clic gauche pour construire le chemin\ndu chevalier vers un dragon. Le chevalier est un\naventurier particulièrement imbu de lui-même et\nn'hésitera pas à aller vers le dragon le plus fort\nmême s'il n'a pas le niveau pour le vaincre. Faites\nattention ! Une fois que vous avez fini votre tour,\nappuyez sur la touche espace, c'est alors le tour du\nchevalier.", couleur="black", taille=taille_texte_regle, police=police,tag='texte')
    texte(350,560, "Bonne chance !", couleur="red", taille=30, police=police,tag='texte')
    texte(50,640, "Échap pour Retour", couleur="lightgrey", taille=28, police=police,tag='texte')

def image_victoire():
    """Définit l'image de victoire"""
    efface_tout()
    redimensionne_fenetre(700,700)
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(220,50, "Victoire !", couleur="green", taille=40, police=police,tag='texte')
    texte(50,150, "Vous avez réussi à vaincre les\ndragons ! Vous avez gagné !", couleur="black", taille=30, police=police,tag='texte')
    texte(50,250, "Appuyez sur une touche pour\ncontinuer", couleur="black", taille=30, police=police,tag='texte')
    image(430, 475, 'coupe.png',ancrage='center', tag='im')
    image(270, 475, image_chevalier,largeur=dimension_chevalier[0]*4,hauteur=dimension_chevalier[1]*4,ancrage='center', tag='im')
    if l1gne!=6 or colonne!=6:
        attend_ev()

def image_defaite():
    """Définit l'image de défaite"""
    efface_tout()
    redimensionne_fenetre(700,700)
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(40,50, "Défaite ! Vous avez perdu !", couleur="red", taille=40, police=police,tag='texte')
    texte(50,125, "Appuyez sur une touche pour\ncontinuer", couleur="black", taille=30, police=police,tag='texte')
    image(280, 325, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(410, 370, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(430, 475, image_dragon,largeur=dimension_dragon[0]*4,hauteur=dimension_dragon[1]*4,ancrage='center', tag='im')
    image(200, 525, image_chevalier_mort,largeur=dimension_chevalier[0]*4,hauteur=dimension_chevalier[1]*4,ancrage='center', tag='im')
    image(180, 570, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')
    image(235, 560, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')
    image(200, 580, 'feu.png',largeur=100,hauteur=200,ancrage='center', tag='im')
    if l1gne!=6 or colonne!=6:
        attend_ev()
    
def image_editeur_taille():
    """Définit l'image de l'éditeur de donjon où l'on choisit la taille du donjon"""
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    texte(150,50, "Éditeur de Donjon", couleur="green", taille=40, police=police,tag='texte')
    texte(50,130, "Choisissez la taille du donjon", couleur="black", taille=30, police=police,tag='texte')
    texte(50,180, "Largeur :\n2\n3\n4\n5\n6\n7\n8\n9\n10", couleur="black", taille=30, police=police,tag='texte')
    texte(400,180, "Hauteur :\n2\n3\n4\n5\n6\n7\n8\n9\n10", couleur="black", taille=30, police=police,tag='texte')
    texte(500,640, "Valider", couleur="red", taille=28, police=police,tag='texte')
    texte(50,650, "Échap pour Retour", couleur="lightgrey", taille=15, police=police,tag='texte')

def image_editeur_donjon():
    """Définit l'interface de l'éditeur de donjon"""
    taille = 95//2
    efface_tout()
    rectangle_blanc = rectangle(0,0,700,700,couleur='white',remplissage='white',tag='im')
    rectangle(0,0,600,600,couleur='black',remplissage='lightgrey',tag='im')
    for i in range(colonne):
        ligne(600/colonne*i,0,600/colonne*i,600,couleur='black',tag='im')
    for i in range(l1gne):
        ligne(0,600/l1gne*i,600,600/l1gne*i,couleur='black',tag='im')

    texte(50,670, "Éditeur de Donjon", couleur="green", taille=12, police=police,tag='texte')
    texte(230,670, "Sauvegarder", couleur="black", taille=12, police=police,tag='texte')
    texte(380,660, "Clic droit pour pivoter les cases\nÉchap pour Retour", couleur="grey", taille=12, police=police,tag='texte')
    image(50+(taille+5)*0,640,"quadruple.png",largeur=taille,hauteur=taille,tag='bouton')
    image(50+(taille+5)*1,640,"triple_haut.png",largeur=taille,hauteur=taille,tag='bouton')
    image(50+(taille+5)*2,640,"ligne_horizontale.png",largeur=taille,hauteur=taille,tag='bouton')
    image(50+(taille+5)*3,640,"angle_bas_droite.png",largeur=taille,hauteur=taille,tag='bouton')
    image(50+(taille+5)*4,640,"bout_droite.png",largeur=taille,hauteur=taille,tag='bouton')
    image(50+(taille+5)*7,640,image_chevalier,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='bouton')
    image(50+(taille+5)*8,640,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='bouton')
    texte(50+(taille+5)*8+10,610, "1", couleur="navy", taille=15, police=police,tag='texte')
    image(50+(taille+5)*9,640,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='bouton')
    texte(50+(taille+5)*9+10,610, "2", couleur="navy", taille=15, police=police,tag='texte')
    image(50+(taille+5)*10,640,image_dragon,largeur=dimension_dragon[0],hauteur=dimension_dragon[1],tag='bouton')
    texte(50+(taille+5)*10+10,610, "3", couleur="navy", taille=15, police=police,tag='texte')


#Représentation interne du jeu

def convertir_clic_souris_en_position(x,y):
    """Fonction qui renvoie la position du clic de la souris"""
    return (x//x0,y//y0)

def convertir_clic_souris_en_position2(x,y):
    """Fonction qui permet de convertir les coordonnées du clic de la souris en coordonnées de la grille qui est de taille 600 par 600"""
    if colonne == 0 or l1gne == 0:
        return 0,0
    x1 = x//(600//colonne)
    y1 = y//(600//l1gne)
    return x1,y1

def recommencer(chaine):
    """Fonction qui permet de recommencer le niveau"""
    global donjon,personnages,liste_tresor,clicdroit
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
    elif chaine == 'Niveau édité':
        donjon = charger_fichier_donjon(charger("niveau_édité.txt"))
        personnages = charger_fichier_personnage(charger("niveau_édité.txt"))
    afficher_donjon(charger_donjon(donjon))
    afficher_perso(personnages)
    liste_tresor = []
    clicdroit = False
    return donjon
"""   
def coordDragons(personnages):
    res = []
    for perso in personnages:
        if perso != 'aventurier' and perso != 'trésor':
            res.append(personnages[perso]['position'])
    n = 3
    if personnages['dragon3']['État'] == 'mort':
        n = 2
    if personnages['dragon2']['État'] == 'mort':
        n = 1
    return res,n

def dragon_cible(lst,n):
    if n == 3:
        return lst[2]
    elif n == 2:
        return lst[1]
    elif n == 1:
        return lst[0]

def intention(donjon, position, position_cible):
    positionDep = position
    if positionDep not in visite:
        visite.append(positionDep)
    if positionDep != position_cible:
        for voisin in voisins(donjon,positionDep):
            if connecte(donjon,positionDep,voisin) and voisin not in visite:
                visite.append(voisin)
                positionDep = voisin
                attente(0.1)
                intention(donjon,positionDep,position_cible)
    print(visite)
    if position_cible not in visite:
        visite.append(position_cible)
        """
'''
def intention(donjon,position,dragons):
    """Fonction récursive qui renvoie le chemin le plus court entre la position du chevalier et celle du dragon accessible le plus fort"""
    global visite
    if position not in visite:
        visite.append(position)
    if position == dragons[0]['position']:
        return visite
    if position == dragons[1]['position']:
        return visite
    if position == dragons[2]['position']:
        return visite
    for voisin in voisins(donjon,position):
        if connecte(donjon,position,voisin) and voisin not in visite:
            visite.append(voisin)
            position2 = voisin
            intention(donjon,position2,dragons)
    return visite
'''
'''def intention(donjon,position,dragons):
    global visite, chemin
    #print(chemin,'<= chemin')
    if position not in visite:
        visite.append(position)
    #else:
       # print(visite,'<= visite')
    print('position',position)
    print('dragon1',dragons[0]['position'])
    print('dragon2',dragons[1]['position'])
    print('dragon3',dragons[2]['position'])
    if position == dragons[0]['position']:
        return (chemin+[position],1)
    if position == dragons[1]['position']:
        return (chemin+[position],2)
    if position == dragons[2]['position']:
        return (chemin+[position],3)
    
    for voisin in voisins(donjon,position):
        if connecte(donjon,position,voisin) and voisin not in visite:
            visite.append(voisin)
            position2 = voisin
            piste = intention(donjon,position2,dragons)
            print(piste,'<= piste')
            if piste != []:
                chemin.append(piste)
            if piste == [] or piste == None:
                print('continue')
                continue
            return piste
    return chemin'''

'''
def intention(donjon,position,dragons):
    global visite,chemin
    print(chemin,'<= chemin')
    print(visite,'<= visite')
    if position not in visite:
        visite.append(position)
    else:
        return []
    if position == dragons[0]['position']:
        return position
    if position == dragons[1]['position']:
        return position
    if position == dragons[2]['position']:
        return position
    for voisin in voisins(donjon,position):
        if connecte(donjon,position,voisin) and voisin not in visite:
            position2 = voisin
            piste = intention(donjon,position2,dragons)
            if piste != []:
                chemin = chemin+[piste]
            if piste == [] or piste == None:
                continue
    print(chemin,'<= chemin')
    return chemin
'''

'''def intention(donjon,position,visite):
    #fonction intention plus ou moins FONCTIONNELLE
    #print(personnages['aventurier']['position'],'<= position chevalier')
    #print(dragons)
    if position not in visite:
        visite.append(position)
    else:
        return None
    if position == personnages['dragon1']['position']:
        return [position]
    if position == personnages['dragon2']['position']:
        return [position]
    if position == personnages['dragon3']['position']:
        return [position]
    for voisin in voisins(donjon,position):
        if connecte(donjon,position,voisin) and voisin not in visite:
            position2 = voisin
            piste = intention(donjon,position2,visite)
            if piste != [] and piste != None:
                print([position]+piste,'<= chemin')
                return [position]+piste
            if piste == [] or piste == None:
                return []'''

def intention(donjon,position,visite):
    #fonction intention plus ou moins FONCTIONNELLE, modification/amélioration de celle-ci
    #print(personnages['aventurier']['position'],'<= position chevalier')
    #print(dragons)
    if position not in visite:
        visite.append(position)
    else:
        return None
    if position == personnages['dragon1']['position'] and personnages['dragon1']['État'] == 'vivant':
        return [position]
    if position == personnages['dragon2']['position'] and personnages['dragon2']['État'] == 'vivant':
        return [position]
    if position == personnages['dragon3']['position'] and personnages['dragon3']['État'] == 'vivant':
        return [position]
    for voisin in voisins(donjon,position):
        if connecte(donjon,position,voisin) and voisin not in visite:
            position2 = voisin
            piste = intention(donjon,position2,visite)
            if piste != [] and piste != None:
                #print([position]+piste,'<= chemin')
                return [position]+piste
            if piste == [] or piste == None:
                return []
    return None

def appliquer_chemin(chemin):
    if chemin != None:
        for i in chemin:
            if personnages['aventurier']['État'] == 'mort':
                break
            if personnages['dragon1']['État'] == 'mort' and personnages['dragon2']['État'] == 'mort' and personnages['dragon3']['État'] == 'mort':
                break
            efface('persoA')
            image(i[1]*x0+50,i[0]*y0+50,image_chevalier,largeur=dimension_chevalier[0],hauteur=dimension_chevalier[1],tag='persoA')
            personnages['aventurier']['position'] = list(i)
            rencontre()
            rencontre_tresor()
            attente(0.5)
    
    
def afficher_intention(chemin):
    """Dessine une ligne rouge qui représente le chemin choisi par le chevalier.
    Prend en argument une liste de tuples qui représente les coordonnées du chemin choisi par le chevalier."""
    #cercle(x1, y1, 3, remplissage="red", tag="chemin")
    #ligne(x1, y1, x2, y2, couleur="red", epaisseur=3,tag="chemin")
    if chemin != None:
        for i in chemin:
            if i != None and i != []:
                y1,x1 = i
                cercle(x1*x0+50, y1*y0+50, 1, couleur='red',remplissage="red", tag="chemin")
            else:
                return
            if chemin.index(i) != len(chemin)-1 and chemin[chemin.index(i)+1] != None and chemin[chemin.index(i)+1] != []:
                y2,x2 = chemin[chemin.index(i)+1]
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
        if i != 'aventurier' and i != 'trésor':
            dragons.append(i)
    for i in dragons:
        if personnages[i]['position'] == personnages['aventurier']['position'] and personnages[i]['État'] == 'vivant':
            if personnages[i]['niveau'] <= personnages['aventurier']['niveau']:
                personnages[i]['État'] = 'mort'
                personnages['aventurier']['niveau'] += 1
            else:
                personnages['aventurier']['État'] = 'mort'
    gagne_perdu()

def rencontre_tresor():
    """Fonction qui permet de savoir si le chevalier rencontre un trésor"""
    global personnages
    if 'trésor' in personnages:
        if personnages['aventurier']['position'][0] == personnages['trésor']['position'][1] and personnages['aventurier']['position'][1] == personnages['trésor']['position'][0]:
            personnages['trésor']['État'] = 'mort'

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

def tresor(position,clicdroit):
    """Fonction ajoutant un trésor dans le donjon à l'endroit du clic droit"""
    if clicdroit == True:
        x,y=position
        x1,y1=convertir_clic_souris_en_position(x,y)
        for perso in personnages:
            if [y1,x1] == personnages[perso]['position']:
                return
        if liste_tresor != []:
            return
        treasure = image(x1*dx+50,y1*dy+50,image_tresor,largeur=dimension_tresor[0],hauteur=dimension_tresor[1],tag='treasure')
        tresor_position = [x1,y1]
        if tresor_position not in liste_tresor:
            liste_tresor.append(tresor_position)
        personnages['trésor'] = {'position':tresor_position,'niveau':'','État':'vivant'}

def carre(x,y):
    """Fonction qui permet de dessiner un carré rouge autour de la position du clic de la souris"""
    global piece_a_placer
    carre = None
    if x == None or y == None:
        return
    if x in range(27,72) and y in range(605,660):
        efface('carré')
        carre = rectangle(27, 617, 74, 664, couleur="red",tag='carré')
        attente(0.1)
        piece_a_placer = quadruple
    elif x in range(79,123) and y in range(605,660):
        efface('carré')
        carre = rectangle(79, 617, 126, 664, couleur="red",tag='carré')
        attente(0.1)
        piece_a_placer = triple_haut
    elif x in range(130,175) and y in range(605,660):
        efface('carré')
        carre = rectangle(130, 617, 177, 664, couleur="red",tag='carré')
        attente(0.1)
        piece_a_placer = ligne_horizontale
    elif x in range(182,230) and y in range(605,660):
        efface('carré')
        carre = rectangle(182, 617, 229, 664, couleur="red",tag='carré')
        attente(0.1)
        piece_a_placer = angle_bas_droite
    elif x in range(237,280) and y in range(605,660):
        efface('carré')
        carre = rectangle(235, 617, 282, 664, couleur="red",tag='carré')
        attente(0.1)
        piece_a_placer = bout_droite
    #print(piece_a_placer)
    return carre

def carre2(x,y):
    """Fonction qui permet de dessiner un carré bleu autour de la position du clic de la souris"""
    global piece_a_placer
    carre = None
    if x == None or y == None:
        return
    if x in range(390,430) and y in range(605,660):
        efface('carré2')
        carre = rectangle(395, 617, 440, 664, couleur="blue",tag='carré2')
        attente(0.1)
        piece_a_placer = 'aventurier'
    elif x in range(440,485) and y in range(605,660):
        efface('carré2')
        carre = rectangle(440, 617, 490, 664, couleur="blue",tag='carré2')
        attente(0.1)
        piece_a_placer = 'dragon1'
    elif x in range(490,540) and y in range(605,660):
        efface('carré2')
        carre = rectangle(490, 617, 540, 664, couleur="blue",tag='carré2')
        attente(0.1)
        piece_a_placer = 'dragon2'
    elif x in range(545,590) and y in range(605,660):
        efface('carré2')
        carre = rectangle(545, 617, 600, 664, couleur="blue",tag='carré2')
        attente(0.1)
        piece_a_placer = 'dragon3'
    #print(perso_a_placer)
    return carre

def grille_donjon_en_creation():
    """Fonction qui permet de créer une grille de hauteur*largeur pour l'éditeur de donjon"""
    grille_edit = []
    for i in range(l1gne):
        grille_edit.append([])
        for j in range(colonne):
            grille_edit[i].append(None)
    #print(grille_edit)
    return grille_edit


#Programme principal
easter_egg_1()
fenetre = cree_fenetre( (l1gne+1)*dx, (colonne+1)*dy)
selection_niveau = ['Niveau 1','Niveau 2','Niveau 3','Niveau 4','Niveau Test','Niveau édité']
page = 'menu'
donjon = charger_fichier_donjon(charger("map_test.txt"))
aventurier = {'position':[0,0],'niveau':1,'État': 'vivant'}
dragon1 = {'position':[0,1],'niveau':1,'État': 'vivant'}
dragon2 = {'position':[1,0],'niveau':2,'État': 'vivant'}
dragon3 = {'position':[1,1],'niveau':3,'État': 'vivant'}
dragons = [dragon1,dragon2,dragon3]
personnages = {'aventurier':aventurier,'dragon1':dragon1,'dragon2':dragon2,'dragon3':dragon3}
visite,chemin = [],[]
position1_clic_droit,position2_clic_droit = None,None
piece_a_placer = None
sauvegarde = charger_fichier_donjon(charger("niveau_édité.txt"))
changement_dim = False
valider=False
donjon_maker = [[None]]
x,y = None,None
x1,y1 = 0,0
clic = 0
while True:
    ev = donne_ev()
    tev = type_ev(ev)
    #print(charger_donjon(donjon_maker))
    if page == 'Éditeur de donjon':
        carre_rouge = carre(x,y)
        carre_bleu = carre2(x,y)
    if page == 'menu':
        redimensionne_fenetre(7*dx,7*dy)
        image_menu()
        liste_tresor = []
    elif page == 'credits':
        image_credits()
    elif page == 'selection_niveau':
        image_selection_niveau()
    elif page == 'selection_niveau_2':
        image_selection_niveau_2()
    elif page == 'règles':
        image_regle()
    elif donjon != None and page in selection_niveau:
        if page == 'Niveau édité':
            if sauvegarde == None:
                page = 'selection_niveau_2'
                texte(145,450,'Aucun donjon n\'a été édité',couleur='red',taille=22,police=police,tag='texte')
                attente(1)
                print('Aucun donjon n\'a été édité')
                continue
            else:
                l1gne = len(sauvegarde)-1-3 #On enlève 3 car on a 3 lignes de personnages
                colonne = len(sauvegarde[0])-1
        #Jeu
        dragons = [personnages['dragon1'],personnages['dragon2'],personnages['dragon3']]
        redimensionne_fenetre( (colonne+1)*dx, (l1gne+1)*dy)
        efface_tout()
        afficher_donjon(charger_donjon(donjon))
        afficher_perso(personnages)
        tresor((x,y),clicdroit)
        chemin = intention(donjon,personnages['aventurier']['position'],dragons)
        afficher_intention(chemin)
        mise_a_jour()

    if tev == "Touche" and page in selection_niveau:
        if touche(ev) == 'r':
            donjon = recommencer(page)
            visite = []
            mise_a_jour()
        if touche(ev) == 'space':
            appliquer_chemin(chemin)

        #à mettre entre guillemets
        """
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
            """
        #jusqu'ici (fonctionnalité en plus pour faire des tests)

    if tev == 'Touche' and page != 'menu':
        print('Appui sur la touche', touche(ev))
        if touche(ev) == 't':
            print(donjon)
        if touche(ev) == 'Escape':
            page = 'menu'
            recommencer(page)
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
        
    elif tev == "ClicDroit":
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic droit au point", (x,y))
        if page == "Éditeur de donjon":
            pivoter(donjon_maker,convertir_clic_souris_en_position2(x,y))
            #afficher_donjon_console(donjon_maker)
        clicdroit = True
        
        #les deux elif suivants sont là pour vérifier que deux salles sont connectées en cliquant dessus (avec un clic droit)
        '''
    elif tev == "ClicDroit" and clic == 0:
        x,y = ordonnee(ev),abscisse(ev)
        print("1er clic droit au point", (x,y))
        position1_clic_droit = convertir_clic_souris_en_position(x,y)
        print(donjon[position1_clic_droit[1]][position1_clic_droit[0]])
        clic = 1
    elif tev == "ClicDroit" and clic == 1:
        z,t = ordonnee(ev),abscisse(ev)
        print("2e clic droit au point", (z,t))
        position2_clic_droit = convertir_clic_souris_en_position(z,t)
        print(donjon[position2_clic_droit[1]][position2_clic_droit[0]])
        clic = 0
    '''
        
    elif tev == "ClicGauche" and page in selection_niveau:
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic gauche au point", (x,y))
        if x in range(0,100*colonne) and y in range(0,100*l1gne):
            pivoter(donjon,(x//dx,y//dy))
            #afficher_donjon_console(donjon)

    elif page == 'Éditeur de donjon - taille':
        image_editeur_taille()
        if tev == 'Quitte':
            break
        if tev == 'ClicGauche':
            x,y = abscisse(ev), ordonnee(ev)
            print("Clic gauche au point", (x,y))
            if x in range(50,90):
                cercle(x, y, 20, couleur="red")
                attente(0.1)
                changement_dim = True
                if y in range(240,265):
                    colonne = 2
                elif y in range(280,315):
                    colonne = 3
                elif y in range(335,365):
                    colonne = 4
                elif y in range(380,410):
                    colonne = 5
                elif y in range(420,445):
                    colonne = 6
                elif y in range(470,500):
                    colonne = 7
                elif y in range(510,540):
                    colonne = 8
                elif y in range(560,595):
                    colonne = 9
                elif y in range(605,630):
                    colonne = 10
            elif x in range(400,440):
                cercle(x, y, 20, couleur="red")
                attente(0.1)
                changement_dim = True
                if y in range(240,265):
                    l1gne = 2
                elif y in range(280,315):
                    l1gne = 3
                elif y in range(335,365):
                    l1gne = 4
                elif y in range(380,410):
                    l1gne = 5
                elif y in range(420,445):
                    l1gne = 6
                elif y in range(470,500):
                    l1gne = 7
                elif y in range(510,540):
                    l1gne = 8
                elif y in range(560,595):
                    l1gne = 9
                elif y in range(605,630):
                    l1gne = 10
            elif x in range(500,620) and y in range(645,675):
                page = 'Éditeur de donjon'
                valider = True
                
    elif page == 'Éditeur de donjon':
        image_editeur_donjon()
        if valider:
            valider = False
            donjon_maker = grille_donjon_en_creation()
        afficher_donjon_maker(charger_donjon(donjon_maker))
        afficher_perso_maker(personnages)
        if tev == "ClicGauche":
            x,y = abscisse(ev), ordonnee(ev)
            print("Clic gauche au point", (x,y))
            if x in range(230,320) and y in range(670,685):
                print('Niveau sauvegardé ! Allez l\'essayer dans la sélection de niveaux p.2 !')
                texte(0, 0, 'Niveau sauvegardé !', couleur='green', taille=18,police=police)
                attente(1)
                ecrire_fichier('niveau_édité.txt',conversion_struc_en_chaine(donjon_maker),conversion_dict_en_chaine(personnages))
                sauvegarde = charger_fichier_donjon(charger("niveau_édité.txt"))
                sauvegarde_perso = charger_fichier_personnage(charger("niveau_édité.txt"))
            if x in range(0,600) and y in range(0,600):
                position = convertir_clic_souris_en_position2(x,y)
                if piece_a_placer in [quadruple, triple_haut, ligne_horizontale, angle_bas_droite, bout_droite]:
                    donjon_maker[position[1]][position[0]] = piece_a_placer
                    #afficher_donjon_console(donjon_maker)
                elif piece_a_placer == 'aventurier':
                    position = list(position)
                    position.reverse()
                    aventurier = {'position': position, 'niveau':1,'État': 'vivant'}
                    personnages['aventurier'] = aventurier
                elif piece_a_placer == 'dragon1':
                    position = list(position)
                    position.reverse()
                    dragon1 = {'position': position, 'niveau':1,'État': 'vivant'}
                    personnages['dragon1'] = dragon1
                elif piece_a_placer == 'dragon2':
                    position = list(position)
                    position.reverse()
                    dragon2 = {'position': position, 'niveau':2,'État': 'vivant'}
                    personnages['dragon2'] = dragon2
                elif piece_a_placer == 'dragon3':
                    position = list(position)
                    position.reverse()
                    dragon3 = {'position': position, 'niveau':3,'État': 'vivant'}
                    personnages['dragon3'] = dragon3
                

        elif tev == 'Quitte':  # on sort de la boucle
            break

    elif tev == "ClicGauche" and page not in selection_niveau:
        x,y = abscisse(ev), ordonnee(ev)
        print("Clic gauche au point", (x,y))
        if page == 'menu':
            if x in range(75,225) and y in range(500,575):
                page = 'selection_niveau'
            elif x in range(75,225) and y in range(600,675):
                page = 'credits'
        elif page == 'selection_niveau_2':
            if x in range(145,500) and y in range(25,125):
                page = 'Éditeur de donjon - taille'
                print(page)
            elif x in range(145,500) and y in range(125,225):
                page = 'Niveau édité'
                print(page)
                donjon = charger_fichier_donjon(charger("niveau_édité.txt"))
                personnages = charger_fichier_personnage(charger("niveau_édité.txt"))
            elif (x in range(550,650) and y in range(415,515)) or (x in range(50,150) and y in range(200,300)):
                easter_egg()
            elif x in range(600,670) and y in range(600,670):
                page = 'selection_niveau'
        elif page == 'selection_niveau':
            if x in range(145,500) and y in range(25,125):
                page = 'règles'
                print(page)
                l1gne,colonne = 6,6
            elif x in range(145,500) and y in range(125,225):
                page = 'Niveau 1'
                print(page)
                recommencer(page)
                l1gne,colonne = 6,6
            elif x in range(145,500) and y in range(225,325):
                page = 'Niveau 2'
                print(page)
                recommencer(page)
                l1gne,colonne = 6,6
            elif x in range(145,500) and y in range(325,425):
                page = 'Niveau 3'
                print(page)
                recommencer(page)
                l1gne,colonne = 6,6
            elif x in range(145,500) and y in range(425,525):
                page = 'Niveau 4'
                print(page)
                recommencer(page)
                l1gne,colonne = 6,6
            elif x in range(145,500) and y in range(525,625):
                l1gne,colonne = 6,6
                page = 'Niveau Test'
                print(page)
                recommencer(page)
            elif (x in range(550,650) and y in range(415,515)) or (x in range(50,150) and y in range(200,300)):
                easter_egg()
            elif x in range(600,670) and y in range(600,670):
                page = 'selection_niveau_2'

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
    """Création d'un donjon aléatoire de l1gne lignes et colonne colonnes"""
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