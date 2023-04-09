"""from fltk import cree_fenetre

from fltk import *


def carre(x, y, cote):
    rectangle(x, y, x + cote, y + cote,
              "red", "red", tag='carre')


cree_fenetre(400, 400)

# dessin initial du carré
cx, cy, taille = 0, 0, 10
carre(cx, cy, taille)

# déplacement en pixels à chaque flèche pressée
dep = 5

while True:
    ev = donne_ev()
    tev = type_ev(ev)

    # déplacement du carré
    dx = 0
    dy = 0
    if tev == 'Quitte':
        break
    if tev == 'Touche':
        nom_touche = touche(ev)
        if nom_touche == 'Left':
            dx = max(-dep, -cx)
        elif nom_touche == 'Right':
            dx = min(dep, 399 - cx - taille)
        elif nom_touche == 'Down':
            dy = min(dep, 399 - cy - taille)
        elif nom_touche == 'Up':
            dy = max(-dep, -cy)
        if dx != 0 or dy != 0:
            efface('carre')
            cx = cx + dx
            cy = cy + dy
            carre(cx, cy, taille)
    mise_a_jour()
ferme_fenetre()"""
"""
from fltk import *

cree_fenetre(400, 400)

while True:
    ev = donne_ev()
    tev = type_ev(ev)

    # Action dépendant du type d'événement reçu :

    if tev == 'Touche':
        print('Appui sur la touche', touche(ev))

    elif tev == "ClicDroit":
        print("Clic droit au point", (abscisse(ev), ordonnee(ev)))

    elif tev == "ClicGauche":
        print("Clic gauche au point", (abscisse(ev), ordonnee(ev)))

    elif tev == 'Quitte':  # on sort de la boucle
        break

    else:  # dans les autres cas, on ne fait rien
        pass

    mise_a_jour()

ferme_fenetre()


dico = {(1, 2): 3, (4, 5): 6}
#dico = {1:(1,54,54,45)}
print(dico)
"""


LABYRINTHE = \
[[3,1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1],
 [0,1,0,0,0,1,1,1,0,0,0,1,1,0,0,0,0,0,0,1],
 [0,0,1,0,1,0,0,0,1,0,1,1,0,0,1,1,1,1,0,1],
 [1,0,0,0,1,0,1,1,1,0,0,0,0,1,1,0,0,0,0,1],
 [1,0,1,1,1,0,0,0,0,0,1,1,1,1,0,0,1,1,1,1],
 [1,0,0,0,0,0,1,1,1,1,1,1,1,1,0,1,1,0,0,0],
 [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,0],
 [0,0,0,0,0,0,0,0,0,0,0,0,4,1,0,0,0,0,0,0],
 [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,0],
 [0,1,1,1,0,1,1,1,0,0,0,0,0,1,1,0,0,1,0,0],
 [0,1,1,1,0,0,1,1,0,1,1,1,0,1,1,0,1,0,1,1],
 [0,1,1,1,0,1,1,1,0,0,0,1,0,0,1,0,0,0,1,1],
 [0,0,0,0,0,1,1,1,1,1,0,1,1,1,1,0,1,1,0,1],
 [0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1],
 [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,1],
 [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1],
 [1,1,1,0,0,0,0,0,0,0,1,1,1,1,1,1,0,1,1,0],
 [1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,0,1,1,0],
 [1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,0],
 [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0]]

LabTx = 20 # Taille x du laboratoire
LabTy = 20

# Code Case Labyrinthe
CHEMIN, MUR, START, END = 0, 1, 3, 4
# Vecteurs de déplacements
HAUT = (-1,0)
DROITE = (0,1)
BAS = (1,0)
GAUCHE = (0,-1)

def getColor(i, j):        
    if LABYRINTHE[i][j] == MUR:
        return "black"
    elif LABYRINTHE[i][j] == START:
        return "blue"
    elif LABYRINTHE[i][j] == END:
        return "green"
    else: 
        return "white"

def drawPlayer(px, py, erase=False):
    if (0 > px) or (px >= LabTx) or (0 > py) or (py >= LabTy):
        return
    rectangle(
            px * TAILLECASE, 
            py * TAILLECASE, 
            (px+1) * TAILLECASE, 
            (py+1) * TAILLECASE, 
            remplissage=getColor(py, px) if erase else "red",
        )
    mise_a_jour()



def move(py, px, vector):
    return py + vector[0], px + vector[1]

def solve(px, py, oldx, oldy):
    """
    Cherche et trouve une solution dans LABYRINTHE
    """
    # ici
    drawPlayer(px, py)
    if (0 > px) or (px >= LabTx) or (0 > py) or (py >= LabTy):
        return False
    if LABYRINTHE[py][px] == MUR:
        return False
    if LABYRINTHE[py][px] == END:
        return True
    
    for direction in [HAUT, DROITE, BAS, GAUCHE]:
        newy, newx = move(py, px, direction)
        if (newx != oldx or newy != oldy):
            if solve(newx, newy, px, py): return True
            else:
                 drawPlayer(newx, newy, erase=True)
    return False



def findStart(labyrinthe):
    """
    Cherche et renvoie les coordonnées x, y du départ sur le terrain

    param : lab
    return : (x, y)
    """
    for i in range(len(labyrinthe)):
        for j in range(len(labyrinthe[i])):
            if 3==labyrinthe[i][j]:
                return (i,j)


px, py = findStart(LABYRINTHE)

from fltk import *

TAILLEX = 1000
TAILLEY = TAILLEX
TAILLECASE = TAILLEX / LabTx

cree_fenetre(TAILLEX, TAILLEY)






for i in range(LabTy):
    for j in range(LabTx):
        rectangle(
            j * TAILLECASE, 
            i *TAILLECASE, 
            (j+1) * TAILLECASE, 
            (i+1) * TAILLECASE, 
            remplissage=getColor(i, j)
        )
mise_a_jour()
attend_clic_gauche()

solve(px, py, -42, -42)

ferme_fenetre()