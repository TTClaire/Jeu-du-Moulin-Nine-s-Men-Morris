from fltk import *


taille_fenetre = 600


###  Définir les fonctions en-dessous de cette ligne

# exemple, à supprimer dans le code définitif
def ma_fonction(mes_parametres):
    pass

### Fin de la zone de définition des fonctions


### Début du programme principal
if __name__ == '__main__':
    cree_fenetre(taille_fenetre, taille_fenetre)

    jouer = True
    while jouer:
        mise_a_jour()

        # gestion des événements
        ev = donne_ev()
        ty = type_ev(ev)
        if ty == 'Quitte':
            ferme_fenetre()
            jouer = False
        elif ty == 'ClicGauche':
            print('Clic gauche :', abscisse(ev), ordonnee(ev))
