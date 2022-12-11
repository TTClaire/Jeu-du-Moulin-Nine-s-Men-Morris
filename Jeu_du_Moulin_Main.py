#Jeu du Moulin#

#Fonctions#
def gagnant_plateau3(grille):
    if (grille[0][0]==grille[1][0]) and (grille[0][0]==grille[2][0]) and (grille[0][0]!='-'):
        return True
    if (grille[3][0]==grille[4][0]) and (grille[3][0]==grille[5][0]) and (grille[3][0]!='-'):
        return True
    if (grille[6][0]==grille[7][0]) and (grille[6][0]==grille[8][0]) and (grille[6][0]!='-'):
        return True
    if (grille[0][0]==grille[3][0]) and (grille[0][0]==grille[6][0]) and (grille[0][0]!='-'):
        return True
    if (grille[1][0]==grille[4][0]) and (grille[1][0]==grille[7][0]) and (grille[1][0]!='-'):
        return True
    if (grille[2][0]==grille[5][0]) and (grille[2][0]==grille[8][0]) and (grille[2][0]!='-'):
        return True
    if (grille[0][0]==grille[4][0]) and (grille[0][0]==grille[8][0]) and (grille[0][0]!='-'):
        return True
    if (grille[2][0]==grille[4][0]) and (grille[2][0]==grille[6][0]) and (grille[2][0]!='-'):
        return True

def moulinX_plateau6(grille):
    global o_pose,moulinX
    if (grille[0][0]==grille[2][0]) and (grille[4]==grille[2][0]) and (grille[0][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[20][0]==grille[22][0]) and (grille[24][0]==grille[22][0]) and (grille[20][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[0][0]==grille[10][0]) and (grille[10]==grille[20][0]) and (grille[0][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[4][0]==grille[14][0]) and (grille[14]==grille[24][0]) and (grille[4][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[6][0]==grille[7][0]) and (grille[7]==grille[8][0]) and (grille[6][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[6][0]==grille[11][0]) and (grille[11]==grille[16][0]) and (grille[6][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[8][0]==grille[13][0]) and (grille[13]==grille[18][0]) and (grille[8][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    if (grille[16][0]==grille[17][0]) and (grille[17]==grille[18][0]) and (grille[16][0]=='X') and moulinX == False:
        o_pose -= 1
        moulinX = True
        return True
    return False

def moulinO_plateau6(grille):
    global x_pose,moulinO
    if (grille[0][0]==grille[2][0]) and (grille[4]==grille[2][0]) and (grille[0][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[20][0]==grille[22][0]) and (grille[24]==grille[22][0]) and (grille[20][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[0][0]==grille[10][0]) and (grille[10]==grille[20][0]) and (grille[0][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[4][0]==grille[14][0]) and (grille[14]==grille[24][0]) and (grille[4][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[6][0]==grille[7][0]) and (grille[7]==grille[8][0]) and (grille[6][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[6][0]==grille[11][0]) and (grille[11]==grille[16][0]) and (grille[6][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[8][0]==grille[13][0]) and (grille[13]==grille[18][0]) and (grille[8][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    if (grille[16][0]==grille[17][0]) and (grille[17]==grille[18][0]) and (grille[16][0]=='X') and moulinO == False:
        x_pose -= 1
        moulinO = True
        return True
    return False

def moulin_defait():
    if moulinX_plateau6(grille,moulinX) == False:
        moulinX = False
    if moulinO_plateau6(grille,moulinO) == False:
        moulinO = False

def gagnant():
    global gagne
    if taille == 3 and gagnant_plateau3(grille):
        gagne = True
    if taille == 6 and t > 12 and o_pose == 2:
        print("Le joueur X remporte la partie")
        gagne = True
        quit()
    if taille == 6 and t > 12 and x_pose == 2:
        print("Le joueur O remporte la partie")
        gagne = True
        quit()


#Programme principal#
taille = int(input('Saisissez une taille de plateau (3, 6, 9 ou 12) '))
while taille != 3 and taille != 6 and taille != 9 and taille != 12:
    taille = int(input('Taille invalide. Veuillez ressaisir '))
print("Le premier joueur joue avec les croix X et le second avec les ronds O.")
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
                print("     0   1   2\n   -------------\n 0",end='')
                for _ in range(taille):
                    for __ in range(taille):
                        print(" | "+str(grille[__+(_*(taille))][0]),end='')
                    if _ == 2:
                        print(" |\n   -------------\n",end='')
                        break
                    print(" |\n   -------------\n",_+1,end='')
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
            print("     0   1   2\n   -------------\n 0",end='')
            for _ in range(taille):
                for __ in range(taille):
                    print(" | "+str(grille[__+(_*(taille))][0]),end='')
                if _ == 2:
                    print(" |\n   -------------\n",end='')
                    break
                print(" |\n   -------------\n",_+1,end='')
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
            print("     0   1   2\n   -------------\n 0",end='')
            for _ in range(taille):
                for __ in range(taille):
                    print(" | "+str(grille[__+(_*(taille))][0]),end='')
                if _ == 2:
                    print(" |\n   -------------\n",end='')
                    break
                print(" |\n   -------------\n",_+1,end='')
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
                while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne):
                    if colonne == c0lonne and ligne == l1gne:
                        print("Vous devez déplacer votre pion !")
                    else:
                        print("Choisissez un emplacement libre !")
                    c0lonne = input("N° de colonne ")
                    l1gne = input("N° de ligne ")
                grille[c0lonne + l1gne * taille][0] = 'X'
                print("     0   1   2\n   -------------\n 0",end='')
                for _ in range(taille):
                    for __ in range(taille):
                        print(" | "+str(grille[__+(_*(taille))][0]),end='')
                    if _ == 2:
                        print(" |\n   -------------\n",end='')
                        break
                    print(" |\n   -------------\n",_+1,end='')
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
                print("     0   1   2\n   -------------\n 0",end='')
                for _ in range(taille):
                    for __ in range(taille):
                        print(" | "+str(grille[__+(_*(taille))][0]),end='')
                    if _ == 2:
                        print(" |\n   -------------\n",end='')
                        break
                    print(" |\n   -------------\n",_+1,end='')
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
                print("     0   1   2\n   -------------\n 0",end='')
                for _ in range(taille):
                    for __ in range(taille):
                        print(" | "+str(grille[__+(_*(taille))][0]),end='')
                    if _ == 2:
                        print(" |\n   -------------\n",end='')
                        break
                    print(" |\n   -------------\n",_+1,end='')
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
                print("     0   1   2\n   -------------\n 0",end='')
                for _ in range(taille):
                    for __ in range(taille):
                        print(" | "+str(grille[__+(_*(taille))][0]),end='')
                    if _ == 2:
                        print(" |\n   -------------\n",end='')
                        break
                    print(" |\n   -------------\n",_+1,end='')
                joueur = 'O'

    print("Le joueur "+str(joueur)+" remporte la partie")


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
            print("     0   1   2   3   4\n   ---------------------\n 0",end='')
            for _ in range(taille-1):
                for __ in range(taille-1):
                    print(" | "+str(grille[__+(_*(taille-1))][0]),end='')
                if _ == 4:
                    print(" |\n   ---------------------\n",end='')
                    break
                print(" |\n   ---------------------\n",_+1,end='')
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
            joueur = 'O'

        gagnant()

        if gagne == False and t % 2 == 0 and o > 0:
            print("\nPhase 1 du jeu\nC'est au tour du joueur O. Posez un pion.")
            print("     0   1   2   3   4\n   ---------------------\n 0",end='')
            for _ in range(taille-1):
                for __ in range(taille-1):
                    print(" | "+str(grille[__+(_*(taille-1))][0]),end='')
                if _ == 4:
                    print(" |\n   ---------------------\n",end='')
                    break
                print(" |\n   ---------------------\n",_+1,end='')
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
            print("     0   1   2   3   4\n   ---------------------\n 0",end='')
            for _ in range(taille-1):
                for __ in range(taille-1):
                    print(" | "+str(grille[__+(_*(taille-1))][0]),end='')
                if _ == 4:
                    print(" |\n   ---------------------\n",end='')
                    break
                print(" |\n   ---------------------\n",_+1,end='')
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
            while grille[c0lonne + l1gne * 5][0] != '-' or (colonne == c0lonne and ligne == l1gne):
                if grille[c0lonne + l1gne * 5][0] == 'X' or grille[c0lonne + l1gne * 5][0] == 'O':
                    print("Cet emplacement n'est pas disponible !")
                if grille[c0lonne + l1gne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer ici !")
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
            grille[c0lonne + l1gne * 5][0] = 'X'


        if gagne == False and t % 2 == 0 and o <= 0 and o_pose > 3 and t > 12:
            print("\nPhase 2 du jeu\nC'est au tour du joueur O. Déplacez un pion vers une case adjacente disponible.")
            print("     0   1   2   3   4\n   ---------------------\n 0",end='')
            for _ in range(taille-1):
                for __ in range(taille-1):
                    print(" | "+str(grille[__+(_*(taille-1))][0]),end='')
                if _ == 4:
                    print(" |\n   ---------------------\n",end='')
                    break
                print(" |\n   ---------------------\n",_+1,end='')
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
            while grille[c0lonne + l1gne * 5][0] != '-' or (colonne == c0lonne and ligne == l1gne):
                if grille[c0lonne + l1gne * 5][0] == 'O' or grille[c0lonne + l1gne * 5][0] == 'X':
                    print("Cet emplacement n'est pas disponible !")
                if grille[c0lonne + l1gne * 5][0] == ' ':
                    print("Vous ne pouvez pas jouer ici !")
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
            grille[c0lonne + l1gne * 5][0] = 'O'


#Classique - Nine's Men Morris#
elif taille == 9:
    print('coucou')


else:
    print('dégage')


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