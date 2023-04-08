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


"""

dico = {(1, 2): 3, (4, 5): 6}
#dico = {1:(1,54,54,45)}
print(dico)
