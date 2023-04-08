# from fltk import *
from fltk import cercle, rectangle, ligne, cree_fenetre, ferme_fenetre, mise_a_jour, \
                 donne_ev, type_ev, abscisse, ordonnee
from math import sqrt 
from random import randint
# rectangle(ax, ay, bx, by, couleur='black', remplissage='', epaisseur=1, tag='')
# cercle(x, y, r, couleur='black', remplissage='', epaisseur=1, tag='')
# ligne(ax, ay, bx, by, couleur='black', epaisseur=1, tag='')

# Plateaux vierges
# paramètres : dimensions du plateau
# origine : (x0,y0)
# carrés  : dimensions des côtés (dx,dy) 
x0, y0 = 100, 100
dx, dy = 100, 100

moulin_protege_3 = { 0:False, 1:False, 2:False,
                        3:False, 4:False, 5:False,
                        6:False, 7:False, 8:False }

moulin_protege_6 = {  0:False,              2:False,                4:False, 
                                6:False,    7:False,      8:False,
                        10:False,  11:False,                13:False, 14:False, 
                                16:False,  17:False,     18:False,
                        20:False,             22:False,               24:False }

moulin_protege_7 = {  0:False,              2:False,                4:False, 
                                6:False,    7:False,      8:False,
                        10:False,  11:False,  12:False,     13:False, 14:False, 
                                16:False,  17:False,     18:False,
                        20:False,             22:False,               24:False }

moulin_protege_9 = {  0:False,                     3:False,                     6:False,
                                8:False,          10:False,          12:False,
                                            16:False,17:False,18:False,
                        21:False, 22:False, 23:False,         25:False, 26:False, 27:False,
                                            30:False,31:False,32:False,
                                36:False,          38:False,          40:False,
                        42:False,                    45:False,                    48:False }

moulin_protege_12= {  0:False,                     3:False,                     6:False,
                                8:False,          10:False,          12:False,
                                            16:False,17:False,18:False,
                        21:False, 22:False, 23:False,         25:False, 26:False, 27:False,
                                            30:False,31:False,32:False,
                                36:False,          38:False,          40:False,
                        42:False,                    45:False,                    48:False }


partie_test, i_partie = [], 0 # entrée
historique = [] # modifié uniquement dans evenement_attente() (sortie)

def couleur_jetons():
    """ choix de la couleur de celui qui commence """
    global couleur_jeton
    global prenom
    input_couleur_jeton = int(input("Qui commence ? 1.Blanc 2.Noir 3.Le hasard décidera 4.Stop "))
    while input_couleur_jeton != 1 and input_couleur_jeton != 2 and input_couleur_jeton != 3 and input_couleur_jeton != 4:
        input_couleur_jeton = int(input("Qui commence ? 1.Blanc 2.Noir 3.Le hasard décidera 4.Stop "))
    if input_couleur_jeton == 4:
        quit()
    if input_couleur_jeton == 3:
        input_couleur_jeton = randint(1,2)
    if input_couleur_jeton == 1:
        couleur_jeton = [ "white", "black" ]
        prenom = [ "Blanc", "Noir " ] 
        print("Le Joueur Blanc commence.")
    if input_couleur_jeton == 2:
        couleur_jeton = [ "black", "white" ]
        prenom = [ "Noir ", "Blanc" ] 
        print("Le Joueur Noir commence.")

def point_to_coordonnees( point, nx ) :
    """ Convertit un numéro de point en coordonnées graphiques (x,y)
   0 <= point < nx*ny
   :param int point : numéro du point
   :return: les coordonnées graphiques (x,y) du point 
    """
    i = point % nx
    j = point // nx
    x = x0 + i*dx
    y = x0 + j*dx
    return x, y
def coordonnees_souris_to_points( x, y, nx ) :
    """ Convertit les coordonnées à partir des coordonnées (x,y) de la souris :
    conversion (x,y) graphique -> point
    :param int x: abcisse graphique du point
    :param int y: ordonnée graphique du point
    :return: numéro du point
    """
    i = int(round( (x-x0) / dx ) )
    j = int(round( (y-y0) / dy ) )
    if 0 <= i and i < nx and 0 <= j and j < nx :
        point = j*nx + i
    else :
        point = -1
    print(point)
    return point

def point_intermediaire(point1, point2, nx) : 
    """ Calcule le point du plateau de jeu au milieu de 2 autres points
    pour tester l'alignement de 3 points (Moulin)
    on calcule les coordonnées du point milieu
    on vérifie qu'elles correspondent à un point du plateau
    :param int point1 : premier point
    :param int point2 : deuxième point
    :return: numéro du point du plateau et -1 sinon
    """
    x1, y1 = point_to_coordonnees( point1, nx )
    x2, y2 = point_to_coordonnees( point2, nx )
    # point milieu
    point3 = -1 # point hors grille par défaut
    x3,y3 = ( (x1+x2)/2, (y1+y2)/2 ) # arrondi pour avoir la valeur entier
    if (x3-x0) % dx == 0 :
        # division exacte en x
        i3 = (x3-x0) // dx
        if (y3-y0) % dy == 0 :
            # division exacte en y
            j3 = (y3-y0) // dy
            point3 = int(nx*j3 + i3)
    return point3

"""
def moulin_protege(point1,point2,point3):
    if (point1 + point2 + point3)/3 == point2:
        points = [point1,point2,point3]
        for i in points:
            moulin_protege_3[i] = True
            moulin_protege_6[i] = True
            moulin_protege_7[i] = True
            moulin_protege_9[i] = True
            moulin_protege_12[i] = True
"""

def plateau_grille( voisins, nx ):
    """ Trace la grille du jeu : lignes et points
    :return: None
    """
    # Fond du plateau de jeu :
    #   carré limitant noir avec fond du plateau beige
    #   marge de dx à l'extérieur
    #   point les plus éloignés (xmax,ymax) de l'origine (0,0)
    xmax, ymax = 0, 0
    for point in voisins.keys() :
        x, y = point_to_coordonnees( point, nx )
        xmax = max(xmax, x)
        ymax = max(ymax, y)
    rectangle(x0-dx,y0-dy, xmax+dx,ymax+dy, "black","beige",3)
    
    # Points et Segments :
    for point1 in voisins.keys() :
        x1, y1 = point_to_coordonnees( point1, nx )
        cercle(x1, y1, 3, remplissage="black",epaisseur=5)
        for point2 in voisins[point1] :
            if point2 > point1 :
                # pour ne pas tracer 2 fois les traits
                x2, y2 = point_to_coordonnees( point2, nx )
                ligne(x1,y1, x2,y2, "black",3)
    return

def change_couleur_jeton( point, nx ) :
    """ Change la couleur d'un jeton pour marquer qu'il a été sélectionné
    :param int point: point à modifier
    :return: None
    """
    x,y = point_to_coordonnees( point, nx )
    cercle(x, y, 12, remplissage="lightgrey")
    mise_a_jour()
    return

def plateau_jetons(tab_points, tab_jetons_1, tab_jetons_2, voisins, nx):
    """
    Met à jour l'affichage des positions des jetons des 2 joueurs
    Doit être appelé après chaque modification des positions des joueurs
    :param list tab_jetons_1: point du joueur 0
    :param list tab_jetons_2: point du joueur 1
    :return: None
    """
    plateau_grille( voisins, nx )
    for point in tab_jetons_1 :
        x,y = point_to_coordonnees( point, nx )
        cercle(x, y, 12, remplissage=couleur_jeton[0])
    for point in tab_jetons_2 :
        x,y = point_to_coordonnees( point, nx )
        cercle(x, y, 12, remplissage=couleur_jeton[1])
    mise_a_jour()
    return

def evenement_attente( nom, voisins, nx ) : # moteur du programme 
    """ boucle d'attente d'un évènement : désignation d'un point de la grille
    :param str nom : nom du joueur dont on attend l'action
    :param list points_autorises: liste des points sur lesquels le joueur doit cliquer
    :return: point cliqué ou fermer_fenetre 
    """
    global historique, partie_test, i_partie 
    fermer_fenetre = False
    ty = None
    while not (ty == 'Quitte' or ty == 'ClicGauche') :
        # Il faut appeler mise_a_jour() avant donne_ev()
        mise_a_jour()
        # gestion des événements :
        ev = donne_ev()
        if ev == None :
            continue
        
        ty = type_ev(ev)
        if ty == 'Quitte':
            point = -1
            fermer_fenetre = True
            break
        elif ty == 'ClicGauche' :
            if i_partie < len(partie_test) : # amélioré ou sinon le supprimé
                point = partie_test[i_partie]
                i_partie += 1
            else :
                # print('Clic gauche :', abscisse(ev), ordonnee(ev))
                x = abscisse(ev)
                y = ordonnee(ev)
                # conversion en points du plateau le plus proche
                point = coordonnees_souris_to_points( x, y, nx ) 
            historique.append( point ) # sauvegarde dans l'historique
            if point == -1 or point not in voisins.keys() : # pour éviter des points n'importe où
                print(f"Joueur {nom} : point hors grille")
                ty = None # pour continuer la boucle
    # pour garder la trace de la partie
    historique.append( point ) 
    return point, fermer_fenetre

def moulin_test(voisins, jetons_joueur, nx) :
    """
    on teste si le point au milieu des 2 autres appartient aux jetons du joueur
    et s'ils sont voisins (reliés par des traits)
    return : tableau des moulins du joueur
             les 3 points du moulin sont dans l'ordre croissant
             afin de les comparer
    """
    moulins_joueur = [] 
    for point1 in jetons_joueur :
        x1,y1 = point_to_coordonnees(point1, nx)
        for point2 in jetons_joueur :
            if point1 >= point2 :
                continue
            # les points sont dans l'ordre point1 < point3 < point2
            # pour comparer les tuples sans ambigüité
            x2,y2 = point_to_coordonnees(point2, nx)
            # point milieu
            point3 = point_intermediaire(point1, point2, nx) # difficulté pas arrondi difficulté de mettre à l'arrondi
            if point3 in jetons_joueur :
                # les 3 points sont alignés
                if point1 in voisins[point3] and point2 in voisins[point3] :
                    moulins_joueur.append( (point1, point3, point2) )
    return moulins_joueur
            
def blocage_test(voisins, joueur, tab_jetons, nx) :  # voir si le joueur est bloqué alors joueur perdu
    adversaire = 1 - joueur
    nb_mouvements = 0
    for jeton in tab_jetons[joueur] : #on prend tt les jetons du joueur
        for point in voisins[jeton] : # on regarde leurs emplacment  
            if ( point in tab_jetons[joueur] or
                 point in tab_jetons[adversaire] ) :
                continue
            else :
                # mouvement possible : jeton -> point
                nb_mouvements += 1
    return nb_mouvements               

def jeu_gagne(nb_jetons, joueur, phase, tab_jetons, moulins) :
    """
    Pour savoir si le jeu est gagné :
    cas 3 jetons : nb_moulins[joueur] > 0
    autres cas   : tab_jetons[joueur] < 3
                   adversaire bloqué
    """
    gagne = False
    if nb_jetons == 3 :
        gagne = len(moulins[joueur]) > 0
    elif phase[joueur] >= 2 :
        adversaire = 1 - joueur
        gagne = len(tab_jetons[adversaire]) < 3

    return gagne # pour le joueur

def joueur_tour( nb_jetons, nb_pions, voisins, nx, joueur,
                 prenom, phase, tab_jetons, moulins ) : # a revoir bcp de chose en double # moteur du programme
    """ toutes les actions du joueur pendant son tour
    phase 1 : point libre
    phase 2 : jeton du joueur + point libre connecté
    phase 3 : jeton du joueur + point libre
    moulin  : jeton de l'adversaire
    """
    
    adversaire = 1 - joueur
    
    if phase[joueur] == 1 :
        # pose d'un jeton sur un point libre
        # tant que le joueur n'a pas posé tous ses nb_pions
        point_libre = -1
        while ( point_libre == -1 or
                point_libre in tab_jetons[joueur] or
                point_libre in tab_jetons[adversaire] ) :
            point_libre, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
            if fermer_fenetre :
                return fermer_fenetre

        # ajout du jeton
        tab_jetons[joueur].append( point_libre )
        nb_pions[joueur] -= 1
        if nb_pions[joueur] == 0 :
            print(f"Joueur {prenom[joueur]} : Passage en phase 2 (Déplacement des jetons)")
            phase[joueur] = 2

        # mises à jour du plateau
        plateau_jetons(voisins.keys(), tab_jetons[0], tab_jetons[1], voisins, nx)
            
    elif phase[joueur] == 2 or phase[joueur] == 3 :
        # sélection  d'un jeton du joueur
        point_joueur = -1
        while ( point_joueur == -1 or
                point_joueur not in tab_jetons[joueur] ) :
            point_joueur, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
            if fermer_fenetre :
                return fermer_fenetre
            
        tab_jetons[joueur].remove( point_joueur )
        # changement de la couleur du point retiré
        change_couleur_jeton( point_joueur, nx )

        if phase[joueur] == 2 :
            # sélection d'un point libre connecté à point 1
            point_libre = -1
            while ( point_libre == -1 or
                    point_libre in tab_jetons[joueur] or
                    point_libre in tab_jetons[adversaire] or
                    point_libre not in voisins[point_joueur] ) :
                point_libre, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
                if fermer_fenetre :
                    return fermer_fenetre
                
            tab_jetons[joueur].append( point_libre )

        elif phase[joueur] == 3 :
            # sélection d'un point libre quelconque
            point_libre = -1
            while ( point_libre == -1 or
                    point_libre in tab_jetons[joueur] or
                    point_libre in tab_jetons[adversaire] ) :
                point_libre, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
                if fermer_fenetre :
                    return fermer_fenetre

            tab_jetons[joueur].append( point_libre )

        # mises à jour du plateau
        plateau_jetons(voisins.keys(), tab_jetons[0], tab_jetons[1], voisins, nx)

    moulins_joueur = moulin_test(voisins, tab_jetons[joueur], nx)
    for moulin in moulins_joueur :
        # exception pour la plateau 3x3
        if nb_jetons == 3 and len(moulins_joueur) > 0 :
            # fin de jeu simplifiée
            break
        # recherche des nouveaux moulins dans la liste des anciens moulins
        if moulin not in moulins[joueur] :
            # pour le jeu à 3 jetons : # mal placé
            print(f"Joueur {prenom[joueur]} : Nouveau Moulin : Prenez un jeton de l'adversaire !")
            point_adversaire = -1
            while point_adversaire not in tab_jetons[adversaire] :
                point_adversaire, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
                if fermer_fenetre :
                    return fermer_fenetre
            # Suppression du jeton de l'adversaire :
            # à faire : d'abord parmi ceux qui ne font pas partie d'un moulin
            tab_jetons[adversaire].remove( point_adversaire )
            # mises à jour du plateau
            plateau_jetons(voisins.keys(), tab_jetons[0], tab_jetons[1], voisins, nx)

            # mise à jour des moulins de l'adversaire
            moulins[adversaire] = moulin_test(voisins, tab_jetons[adversaire], nx)
            # joueur peut retirer un pion d'adversaire
    moulins[joueur] = moulins_joueur
    
    return fermer_fenetre

def plateau_jeu(voisins, nb_jetons) : 
    global moulins
    """
    entrée : x0, dx, voisins, nb_jetons
    boucle sur l'alternance des joueurs
    ouverture/fermeture de la fenêtre graphique
    """
    # dimension de la grille : # trouver peut-etre plus simple
    nx2 = max(voisins.keys()) + 1 # donne le dernier points en bas à droite
    nx = int(sqrt(nx2))  #carré parfait
    assert( nx**2 == nx2 ) # vérifie c'est bien un carré
    # ouverture fenêtre : adaptée à la taille du plateau
    cree_fenetre( (nx+1)*dx, (nx+1)*dy ) # créee la fenetre par rapport à la grille

    nb_pions   = [ nb_jetons, nb_jetons ] # nombre de jetons initial
    tab_jetons = [ [], [] ] # positions des jetons des  joueurs
    phase      = [  1,  1 ] # phase de pose pour les 2 joueurs
    moulins    = [ [], [] ] # moulins existants par joueur
    plateau_jetons(voisins.keys(), tab_jetons[0], tab_jetons[1], voisins, nx)
    
    joueur = 0
    while joueur == 0 or joueur == 1 :
        # nouveau joueur (à terminer)
        fermer_fenetre = joueur_tour( nb_jetons, nb_pions, voisins, nx, joueur,
                                      prenom, phase, tab_jetons, moulins )
        if fermer_fenetre :
            break
        
        # mises à jour du plateau
        plateau_jetons(voisins.keys(), tab_jetons[0], tab_jetons[1], voisins, nx)

        # pour savoir si le jeu est gagné :
        # cas 3 jetons : nb_noulins[joueur] > 0
        # autres cas   : tab_jetons[joueur] < 3
        #                adversaire bloqué
        adversaire = 1 - joueur
        nb_mouvements = blocage_test(voisins, adversaire, tab_jetons, nx)
        gagne = False
        if phase[adversaire] == 2 and nb_mouvements == 0 :
            gagne = True
            print(f"Joueur {prenom[adversaire]} : bloqué.")
        if gagne or jeu_gagne(nb_jetons, joueur, phase, tab_jetons, moulins) :
            print(f"Joueur {prenom[joueur]} : a gagné.")
            print("Fermez la fenêtre graphique.")
            break

        # à l'autre joueur de jouer
        joueur = 1 - joueur
                

    while not fermer_fenetre :
        # attente de "Quitter"
        point, fermer_fenetre = evenement_attente( prenom[joueur], voisins, nx )
    ferme_fenetre()
    
    print("Historique de la partie :\n",historique)
    return

def main() :
    """
    Choix du jeu et des options
    """
    global partie_test
    # connectivité : clé = point , voisins[clé] = liste des points reliés à point
    # État des cases de la grille # Déplacement adjacent possible dans un tuple #
    # coordonnées : voisins[n] : i = n % 3 ; j = n // 3 -> x = x0+i*dx, y=y0+j*dy

    voisins_3 = { 0:(3,4,1), 1:(0,4,2),           2:(1,4,5),
                  3:(6,4,0), 4:(0,1,2,3,5,6,7,8), 5:(2,4,8),
                  6:(7,4,3), 7:(8,4,6),           8:(5,4,7) }

    voisins_6 = {  0:(2,10),                   2:(0,4,7),                   4:(2,14), 
                                 6:(7,11),     7:(2,6,8),     8:(7,13),
                  10:(0,11,20), 11:(6,10,16),                13:(8,14,18), 14:(4,13,24), 
                                16:(11,17),   17:(16,18,22), 18:(13,17),
                  20:(10,22),                 22:(17,20,24),               24:(14,22) }

    voisins_7 = {  0:(2,10),                      2:(0,7,4),                         4:(2,14), 
                                 6:(7,11),        7:(2,6,12,8),     8:(7,13),
                  10:(0,11,20), 11:(10,16,12,6), 12:(11,17,13,7),  13:(12,18,14,8), 14:(4,13,24), 
                                16:(11,17),      17:(12,16,18,22), 18:(13,17),
                  20:(10,22),                    22:(17,20,24),                     24:(14,22) }

    voisins_9 = {  0:(3,21),                                     3:(0,6,10),                                        6:(3,27),
                                 8:(10,22),                     10:(3,8,12,17),                  12:(10,26),
                                                 16:(17,23),    17:(10,16,18),    18:(17,25),
                  21:(0,22,42), 22:(8,21,23,36), 23:(16,22,30),                   25:(18,26,32), 26:(12,25,27,40), 27:(6,26,48),
                                                 30:(23,31),    31:(30,32,38),    32:(25,31),
                                36:(22,38),                     38:(31,36,40,45),                40:(26,38),
                  42:(21,45),                                   45:(38,42,48),                                     48:(27,45) }

    voisins_12 = { 0:(3,8,21),                                     3:(0,6,10),                                        6:(3,12,27),
                                  8:(0,10,16,22),                 10:(3,8,12,17),                  12:(6,10,18,26),
                                                   16:(8,17,23),  17:(10,16,18),    18:(12,17,25),
                  21:(0,22,42),  22:(8,21,23,36),  23:(16,22,30),                   25:(18,26,32), 26:(12,25,27,40), 27:(6,26,48),
                                                   30:(23,31,36), 31:(30,32,38),    32:(25,31,40),
                                 36:(22,30,38,42),                38:(31,36,40,45),                40:(26,32,38,48),
                  42:(21,36,45),                                  45:(38,42,48),                                     48:(27,40,45) }

    """
    # pour activer la partie enregistrée, cliquer dans la fenêtre
    # cela donne le temps de voir les mouvements
    partie_3_jetons = [ 4, 2, 3, 5, 8, 0, 4, 7, 2, 1, 3, 6 ] # partie complète phases 1+2
    # partie partielle (phase 1)
    partie_6_jetons = [ 2, 7, 11, 10, 17, 22, 13, 14, 4, 0, 20, 18 ] # début de partie
    partie_7_jetons = [ 12, 13, 7, 17, 2, 17, 17, 11, 10, 4, 0, 20, 8, 18 ] # phase 1 de partie
    partie_9_jetons = [ 21, 0, 22, 3, 23, 3, 3, 16, 6, 16, 16, 8, 17, 10,
                        18, 10, 10, 25, 12, 25, 30, 10 ] # début de partie
    partie_12_jetons = []
    """

    choix = "?"
    while choix != '' :

        couleur_jetons()
        choix = "?"
        while choix not in [ "3", "6", "7", "9", "12", '' ] :
            choix = input("Combien de jetons : 3, 6, 7, 9 ou 12 (CR to stop) ? ")
            
        if choix == "3" :
            #partie_test = partie_3_jetons
            plateau_jeu(voisins_3, 3)
        elif choix == "6" :
            #partie_test = partie_6_jetons
            plateau_jeu(voisins_6, 6)
        elif choix == "7" :
            plateau_jeu(voisins_7, 7)
        elif choix == "9" :
            #partie_test = partie_9_jetons
            plateau_jeu(voisins_9, 9)
        elif choix == "12" :
            plateau_jeu(voisins_12, 12)
    return

main()
