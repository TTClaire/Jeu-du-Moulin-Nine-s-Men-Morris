#Jeu du Moulin#
from random import randint

#Fonctions#

def gagnant_plateau3(grille):
    """
    Détection de la formation d'un moulin et donc d'une victoire en plateau de taille 3
    Prend en argument la grille (qui définit l'état des cases et qui est un dictionnaire de liste de caractère) 
    et renvoie True si une ligne, colonne ou diagonale est remplie d'un même symbole.
    """
    #Lignes#
    if (grille[0][0]==grille[1][0]) and (grille[0][0]==grille[2][0]) and (grille[0][0]!='-'):
        return True
    if (grille[3][0]==grille[4][0]) and (grille[3][0]==grille[5][0]) and (grille[3][0]!='-'):
        return True
    if (grille[6][0]==grille[7][0]) and (grille[6][0]==grille[8][0]) and (grille[6][0]!='-'):
        return True
    #Colonnes#
    if (grille[0][0]==grille[3][0]) and (grille[0][0]==grille[6][0]) and (grille[0][0]!='-'):
        return True
    if (grille[1][0]==grille[4][0]) and (grille[1][0]==grille[7][0]) and (grille[1][0]!='-'):
        return True
    if (grille[2][0]==grille[5][0]) and (grille[2][0]==grille[8][0]) and (grille[2][0]!='-'):
        return True
    #Diagonales#
    if (grille[0][0]==grille[4][0]) and (grille[0][0]==grille[8][0]) and (grille[0][0]!='-'):
        return True
    if (grille[2][0]==grille[4][0]) and (grille[2][0]==grille[6][0]) and (grille[2][0]!='-'):
        return True

def moulinX_plateau6(grille):
    global moulinX
    if (grille[0][0]==grille[2][0]) and (grille[4][0]==grille[2][0]) and (grille[0][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[20][0]==grille[22][0]) and (grille[24][0]==grille[22][0]) and (grille[20][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[0][0]==grille[10][0]) and (grille[10][0]==grille[20][0]) and (grille[0][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[4][0]==grille[14][0]) and (grille[14][0]==grille[24][0]) and (grille[4][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[6][0]==grille[7][0]) and (grille[7][0]==grille[8][0]) and (grille[6][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[6][0]==grille[11][0]) and (grille[11][0]==grille[16][0]) and (grille[6][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[8][0]==grille[13][0]) and (grille[13][0]==grille[18][0]) and (grille[8][0]=='X') and moulinX == False:
        moulinX = True
        return True
    if (grille[16][0]==grille[17][0]) and (grille[17][0]==grille[18][0]) and (grille[16][0]=='X') and moulinX == False:
        moulinX = True
        return True
    return False

def moulinO_plateau6(grille):
    global moulinO
    if (grille[0][0]==grille[2][0]) and (grille[4][0]==grille[2][0]) and (grille[0][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[20][0]==grille[22][0]) and (grille[24][0]==grille[22][0]) and (grille[20][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[0][0]==grille[10][0]) and (grille[10][0]==grille[20][0]) and (grille[0][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[4][0]==grille[14][0]) and (grille[14][0]==grille[24][0]) and (grille[4][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[6][0]==grille[7][0]) and (grille[7][0]==grille[8][0]) and (grille[6][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[6][0]==grille[11][0]) and (grille[11][0]==grille[16][0]) and (grille[6][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[8][0]==grille[13][0]) and (grille[13][0]==grille[18][0]) and (grille[8][0]=='X') and moulinO == False:
        moulinO = True
        return True
    if (grille[16][0]==grille[17][0]) and (grille[17][0]==grille[18][0]) and (grille[16][0]=='X') and moulinO == False:
        moulinO = True
        return True
    return False

def moulin_defait():
    global moulinO,moulinX
    if moulinX_plateau6(grille) == False:
        moulinX = False
    if moulinO_plateau6(grille) == False:
        moulinO = False


def gagnant():
    """
    Permet de déterminer s'il y a un gagnant et de changer la variable global gagne pour que la partie se termine.
    La fonction ne prend pas d'argument
    """
    global gagne
    if taille == 3 and gagnant_plateau3(grille):    #S'il y a formation d'un moulin, la partie se termine et le vainqueur est déterminé par la dernière valeur que prend la variable "joueur"#
        gagne = True
    if (taille == 6 or taille == 9 or taille == 12) and t > 12 and o_pose <= 2:     #La partie ne peut se terminer qu'en phase 2 ou 3 donc tour (t) est supérieur à 12 (le nombre de jetons posés dans la phase 1). Si le joueur adverse O n'a plus que deux pions alors il perd et c'est la fin de la partie. La fonction renvoie le vainqueur.#
        gagne = True
        return 'X'
    if (taille == 6 or taille == 9 or taille == 12) and t > 12 and x_pose <= 2:     #Si le joueur adverse X n'a plus que deux jetons, la partie se termine et le joueur O gagne. La fonction renvoie le vainqueur.#
        gagne = True
        return 'O'

def plateau_3(grille): 
    """
    Prend en argument la grille (l'état des cases) et affiche le plateau de taille 3. Une version plus simple à comprendre de ce bout de code se trouve tout en bas
    """
    print("     0   1   2\n   -------------\n 0",end='')
    for _ in range(taille):
        for __ in range(taille):
            print(" | "+str(grille[__+(_*(taille))][0]),end='')
        if _ == 2:
            print(" |\n   -------------\n",end='')
            break
        print(" |\n   -------------\n",_+1,end='')

def plateau_6(grille):
    """
    Prend en argument la grille (l'état des cases) et affiche le plateau de taille 6.
    """
    print("     0   1   2   3   4\n   ---------------------\n 0",end='')
    for _ in range(taille-1):
        for __ in range(taille-1):
            print(" | "+str(grille[__+(_*(taille-1))][0]),end='')
        if _ == 4:
            print(" |\n   ---------------------\n",end='')
            break
        print(" |\n   ---------------------\n",_+1,end='')

def plateau_9et12():
    """
    Prend en argument la grille (l'état des cases) et affiche le plateau de taille 9.
    """
    print("     0   1   2   3   4   5   6\n   -----------------------------\n 0",end='')
    for _ in range(7):
        for __ in range(7):
            print(" | "+str(grille[__+(_*(7))][0]),end='')
        if _ == 6:
            print(" |\n   -----------------------------\n",end='')
            break
        print(" |\n   -----------------------------\n",_+1,end='')

def adjacent_p3(grille):
    """
    Prend en argument la grille et renvoie True si une case est adjacente au pion sinon False
    """
    for _ in grille[colonne + ligne * taille][1]:
        #print(_)
        if (c0lonne + l1gne * taille) == _:
            return True
    return False

def adjacent_p6(grille):
    """
    Prend en argument la grille et renvoie True si une case est adjacente au pion sinon False
    """
    for _ in grille[colonne + ligne * (taille-1)][1]:
        #print(_)
        if (c0lonne + l1gne * (taille-1)) == _:
            return True
    return False


#Programme principal#

continuer = input("Un des joueurs doit choisir pile ou face. S'il devine juste, il sera le joueur 1 sinon le 2.")
if randint(0,1) == 0:
    print('Face')
else:
    print('Pile')
continuer = input('Continuer')
print("Le premier joueur joue avec les croix X et le second avec les ronds O.")

taille = int(input('Saisissez une taille de plateau (3, 6, 9 ou 12) '))
while taille != 3 and taille != 6 and taille != 9 and taille != 12:     #Si la taille n'est pas comprise dans 3,6,9 ou 12, on redemande la taille#
    taille = int(input('Taille invalide. Veuillez ressaisir '))

joueur = 'X'
x = taille
x_pose = 0
o = taille
o_pose = 0

#Three Men's Morris#
if taille == 3:
    phase = int(input('En deuxième phase, voulez-vous jouer en phase 2 (déplacement des pions vers les cases adjacentes uniquement) ou en phase 3 (saut des pions vers les cases de votre choix) ? '))

    grille = {0:["-",(1,3,4)],1:["-",(0,2,4)],          2:["-",(1,4,5)],
              3:["-",(0,4,6)],4:["-",(0,1,2,3,5,6,7,8)],5:["-",(2,4,8)],
              6:["-",(3,4,7)],7:["-",(4,6,8)],          8:["-",(4,5,7)]}
    t = 0
    gagne = False
    while gagne == False:
        t += 1

        #Phase 1#
        gagnant()
        if gagne == True:
            break

        if gagne == False and t % 2 == 1 and x > 0:
            print("\nPhase 1 du jeu\nC'est au tour du joueur X. Posez un pion.")
            if t == 1:
                plateau_3(grille)
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * taille][0] != '-':
                print("Case déjà jouée ! Jouez en une autre.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            grille[colonne + ligne * taille][0] = 'X'
            x -= 1
            print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            plateau_3(grille)
            joueur = 'X'

        gagnant()
        if gagne == True:
            break

        if gagne == False and t % 2 == 0 and o > 0:
            print("\nPhase 1 du jeu\nC'est au tour du joueur O. Posez un pion.")
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * taille][0] != '-':
                print("Case déjà jouée ! Jouez en une autre.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            grille[colonne + ligne * taille][0] = 'O'
            o -= 1
            print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            plateau_3(grille)
            joueur = 'O'

        #Phase 2#
        if phase == 2:
            gagnant()
            if gagne == True:
                break

            if gagne == False and t % 2 == 1 and x <= 0 and t > 6:
                print("Phase 3 du jeu\nC'est au tour du joueur X. Déplacez un pion.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                while grille[colonne + ligne * taille][0] != "X":
                    print("Choisissez un de vos pions à déplacer !")
                    colonne = int(input("N° de colonne "))
                    ligne = int(input("N° de ligne "))
                print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
                grille[colonne + ligne * taille][0] = '-'
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
                while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent_p3(grille):
                    if colonne == c0lonne and ligne == l1gne:
                        print("Vous devez déplacer votre pion !")
                    elif not adjacent_p3(grille):
                        print('Déplacez votre pion sur une case adjacente !')
                    else:
                        print("Choisissez un emplacement libre !")
                    c0lonne = input("N° de colonne ")
                    l1gne = input("N° de ligne ")
                grille[c0lonne + l1gne * taille][0] = 'X'
                plateau_3(grille)
                joueur = 'X'

            gagnant()
            if gagne == True:
                break

            if gagne == False and t % 2 == 0 and o <= 0 and t > 6:
                print("Phase 3 du jeu\nC'est au tour du joueur O. Déplacez un pion.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                while grille[colonne + ligne * taille][0] != "O":
                    print("Choisissez un de vos pions à déplacer !")
                    colonne = int(input("N° de colonne "))
                    ligne = int(input("N° de ligne "))
                print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
                grille[colonne + ligne * taille][0] = '-'
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
                while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent_p3(grille):
                    if colonne == c0lonne and ligne == l1gne:
                        print("Vous devez déplacer votre pion !")
                    elif not adjacent_p3(grille):
                        print('Déplacez votre pion sur une case adjacente !')
                    else:
                        print("Choisissez un emplacement libre !")
                    c0lonne = int(input("N° de colonne "))
                    l1gne = int(input("N° de ligne "))
                grille[c0lonne + l1gne * taille][0] = 'O'
                plateau_3(grille)
                joueur = 'O'

        #Phase 3#
        else:
            gagnant()
            if gagne == True:
                break

            if gagne == False and t % 2 == 1 and x <= 0 and t > 6:
                print("Phase 3 du jeu\nC'est au tour du joueur X. Déplacez un pion.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                while grille[colonne + ligne * taille][0] != "X":
                    print("Choisissez un de vos pions à déplacer !")
                    colonne = int(input("N° de colonne "))
                    ligne = int(input("N° de ligne "))
                print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
                grille[colonne + ligne * taille][0] = '-'
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
                while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne):
                    if colonne == c0lonne and ligne == l1gne:
                        print("Vous devez déplacer votre pion !")
                    else:
                        print("Choisissez un emplacement libre !")
                    c0lonne = input("N° de colonne ")
                    l1gne = input("N° de ligne ")
                grille[c0lonne + l1gne * taille][0] = 'X'
                plateau_3(grille)
                joueur = 'X'

            gagnant()
            if gagne == True:
                break

            if gagne == False and t % 2 == 0 and o <= 0 and t > 6:
                print("Phase 3 du jeu\nC'est au tour du joueur O. Déplacez un pion.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                while grille[colonne + ligne * taille][0] != "O":
                    print("Choisissez un de vos pions à déplacer !")
                    colonne = int(input("N° de colonne "))
                    ligne = int(input("N° de ligne "))
                print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
                grille[colonne + ligne * taille][0] = '-'
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
                while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne):
                    if colonne == c0lonne and ligne == l1gne:
                        print("Vous devez déplacer votre pion !")
                    else:
                        print("Choisissez un emplacement libre !")
                    c0lonne = int(input("N° de colonne "))
                    l1gne = int(input("N° de ligne "))
                grille[c0lonne + l1gne * taille][0] = 'O'
                plateau_3(grille)
                joueur = 'O'

    print("Le joueur "+str(joueur)+" remporte la partie !")


#Six Men's Morris#
elif taille == 6:
    grille = {0:["-",(2,10)],    1:[" "],           2:["-",(0,4,7)],    3:[" "],           4:["-",(2,14)],
              5:[" "],           6:["-",(7,11)],    7:["-",(2,6,8)],    8:["-",(7,13)],    9:[" "],
             10:["-",(0,11,20)],11:["-",(6,10,16)],12:[" "],           13:["-",(8,14,18)],14:["-",(4,13,24)],
             15:[" "],          16:["-",(11,17)],  17:["-",(16,18,22)],18:["-",(13,17)],  19:[" "],
             20:["-",(10,22)],  21:[" "],          22:["-",(17,20,24)],23:[" "],          24:["-",(14,22)]}
    t = 0
    moulinX = False
    moulinO = False
    gagne = False
    while gagne == False:
        t += 1

        #Phase 1#
        gagnant()

        if gagne == False and t % 2 == 1 and x > 0:
            print("\nPhase 1 du jeu\nC'est au tour du joueur X. Posez un pion.")
            plateau_6(grille)
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * 5][0] != '-':
                if grille[colonne + ligne * 5][0] == 'X' or grille[colonne + ligne * 5][0] == 'O':
                    print("Case déjà jouée ! Jouez en une autre.")
                if grille[colonne + ligne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer sur cet emplacement ! Jouez sur une autre case.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
            print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            grille[colonne + ligne * 5][0] = 'X'
            x -= 1
            x_pose += 1

            if moulinX_plateau6(grille):
                o_pose -= 1
                plateau_6(grille)
                print("Éjectez un pion adverse !")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
                while grille[colonne + ligne * 5][0] != 'O':
                    print("Éjectez un pion adverse !")
                    colonne = int(input("N° de colonne "))
                    ligne = int(input("N° de ligne "))
                grille[colonne + ligne * 5][0] = '-'
            
            joueur = 'O'

        gagnant()

        if gagne == False and t % 2 == 0 and o > 0:
            print("\nPhase 1 du jeu\nC'est au tour du joueur O. Posez un pion.")
            plateau_6(grille)
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * 5][0] != '-':
                if grille[colonne + ligne * 5][0] == 'X' or grille[colonne + ligne * 5][0] == 'O':
                    print("Case déjà jouée ! Jouez en une autre.")
                if grille[colonne + ligne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer sur cet emplacement ! Jouez sur une autre case.")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
            print("Vous avez joué la case ("+str(colonne)+","+str(ligne)+")")
            grille[colonne + ligne * 5][0] = 'O'
            o -= 1
            o_pose += 1
            joueur = 'X'

        #Phase 2#
        print(x_pose,o_pose)
        if gagne == False and t % 2 == 1 and x <= 0 and x_pose > 3 and t > 12:
            print("\nPhase 2 du jeu\nC'est au tour du joueur X. Déplacez un pion vers une case adjacente disponible.")
            plateau_6(grille)
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * 5][0] != 'X':
                if grille[colonne + ligne * 5][0] == '-' or grille[colonne + ligne * 5][0] == 'O' or grille[colonne + ligne * 5][0] == ' ':
                    print("Déplacez un de vos pions !")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
            print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
            grille[colonne + ligne * 5][0] = '-'
            c0lonne = int(input("N° de colonne "))
            l1gne = int(input("N° de ligne "))
            while grille[c0lonne + l1gne * 5][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent_p6(grille):
                if grille[c0lonne + l1gne * 5][0] == 'X' or grille[c0lonne + l1gne * 5][0] == 'O':
                    print("Cet emplacement n'est pas disponible !")
                if not adjacent_p6(grille):
                    print("Déplacez votre pion sur une case adjacente !")
                if grille[c0lonne + l1gne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer ici !")
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
            grille[c0lonne + l1gne * 5][0] = 'X'


        if gagne == False and t % 2 == 0 and o <= 0 and o_pose > 3 and t > 12:
            print("\nPhase 2 du jeu\nC'est au tour du joueur O. Déplacez un pion vers une case adjacente disponible.")
            plateau_6(grille)
            colonne = int(input("N° de colonne "))
            ligne = int(input("N° de ligne "))
            while grille[colonne + ligne * 5][0] != 'O':
                if grille[colonne + ligne * 5][0] == '-' or grille[colonne + ligne * 5][0] == 'X' or grille[colonne + ligne * 5][0] == ' ':
                    print("Déplacez un de vos pions !")
                colonne = int(input("N° de colonne "))
                ligne = int(input("N° de ligne "))
            print("Vous allez déplacer le pion en ("+str(colonne)+","+str(ligne)+") vers")
            grille[colonne + ligne * 5][0] = '-'
            c0lonne = int(input("N° de colonne "))
            l1gne = int(input("N° de ligne "))
            while grille[c0lonne + l1gne * 5][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent_p6(grille):
                if grille[c0lonne + l1gne * 5][0] == 'X' or grille[c0lonne + l1gne * 5][0] == 'O':
                    print("Cet emplacement n'est pas disponible !")
                if not adjacent_p6(grille):
                    print("Déplacez votre pion sur une case adjacente !")
                if grille[c0lonne + l1gne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer ici !")
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
            grille[c0lonne + l1gne * 5][0] = 'O'


#Classique - Nine's Men Morris#
elif taille == 9:
    grille = { 0:["-",(3,21)],    1:[" "],              2:[" "],            3:["-",(0,6,10)],      4:[" "],            5:[" "],               6:["-",(3,27)],
               7:[" "],           8:["-",(10,22)],      9:[" "],           10:["-",(3,8,12,17)],  11:[" "],           12:["-",(10,26)],      13:[" "],
              14:[" "],          15:[" "],             16:["-",(17,23)],   17:["-",(10,16,18)],   18:["-",(17,25)],   19:[" "],              20:[" "],
              21:["-",(0,22,42)],22:["-",(8,21,23,36)],23:["-",(16,22,30)],24:[" "],              25:["-",(18,26,32)],26:["-",(12,25,27,40)],27:["-",(6,26,48)],
              28:[" "],          29:[" "],             30:["-",(23,31)],   31:["-",(30,32,38)],   32:["-",(25,31)],   33:[" "],              34:[" "],
              35:[" "],          36:["-",(22,38)],     37:[" "],           38:["-",(31,36,40,45)],39:[" "],           40:["-",(26,38)],      41:[" "],
              42:["-",(21,45)],  43:[" "],             44:[" "],           45:["-",(38,42,48)],   46:[" "],           47:[" "],              48:["-",(27,45)]}
    plateau_9et12()


#Twelve Men's Morris#
else:
    grille = { 0:["-",(3,8,21)],   1:[" "],               2:[" "],            3:["-",(0,6,10)],      4:[" "],            5:[" "],               6:["-",(3,12,27)],
               7:[" "],            8:["-",(0,10,16,22)],  9:[" "],           10:["-",(3,8,12,17)],  11:[" "],           12:["-",(6,10,18,26)], 13:[" "],
              14:[" "],           15:[" "],              16:["-",(8,17,23)], 17:["-",(10,16,18)],   18:["-",(12,17,25)],19:[" "],              20:[" "],
              21:["-",(0,22,42)], 22:["-",(8,21,23,36)], 23:["-",(16,22,30)],24:[" "],              25:["-",(18,26,32)],26:["-",(12,25,27,40)],27:["-",(6,26,48)],
              28:[" "],           29:[" "],              30:["-",(23,31,36)],31:["-",(30,32,38)],   32:["-",(25,31,40)],33:[" "],              34:[" "],
              35:[" "],           36:["-",(22,30,38,42)],37:[" "],           38:["-",(31,36,40,45)],39:[" "],           40:["-",(26,32,38,48)],41:[" "],
              42:["-",(21,36,45)],43:[" "],              44:[" "],           45:["-",(38,42,48)],   46:[" "],           47:[" "],              48:["-",(27,40,45)]}
    plateau_9et12()


#Plateau 3 - code simple mais plus long#
"""
def afficher_grille(grille):
    print("     0   1   2")
    print("   -------------")
    print("0 ",end='')
    for _ in range(3):
        print(" | "+str(grille[_]),end='')
    print(" |")
    print("   -------------")
    print("1 ",end='')
    for _ in range(3):
        print(" | "+str(grille[_+3]),end='')
    print(" |")
    print("   -------------")
    print("2 ",end='')
    for _ in range(3):
        print(" | "+str(grille[_+6]),end='')
    print(" |")
    print("   -------------")
"""

#Plateau 6 - code simple mais plus long#
"""
    print("     0   1   2   3   4\n   ---------------------\n0 ",end='')
    for _ in range(5):
        print(" | "+str(grille[_][0]),end='')
    print(" |\n   ---------------------\n1 ",end='')
    for _ in range(5):
        print(" | "+str(grille[_+5][0]),end='')
    print(" |\n   ---------------------\n2 ",end='')
    for _ in range(5):
        print(" | "+str(grille[_+10][0]),end='')
    print(" |\n   ---------------------\n3 ",end='')
    for _ in range(5):
        print(" | "+str(grille[_+15][0]),end='')
    print(" |\n   ---------------------\n4 ",end='')
    for _ in range(5):
        print(" | "+str(grille[_+20][0]),end='')
    print(" |\n   ---------------------")
    """