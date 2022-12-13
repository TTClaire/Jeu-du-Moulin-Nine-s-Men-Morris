#Test TT#

taille = 3
joueur = 'X'
x = taille
x_pose = 0
o = taille
o_pose = 0
grille = {0:["-",(1,3,4)],1:["-",(0,2,4)],          2:["-",(1,4,5)],
              3:["-",(0,4,6)],4:["-",(0,1,2,3,5,6,7,8)],5:["-",(2,4,8)],
              6:["-",(3,4,7)],7:["-",(4,6,8)],          8:["-",(4,5,7)]}

t = (0,1,2,3)

colonne = int(input())
ligne = int(input())
c0lonne = 1
l1gne = 1
grille[colonne + ligne * taille][0] = 'X'
print(grille[colonne + ligne * taille][1])
print('test')
def adjacent():
    for _ in t:
        if _ == (colonne + ligne * 3):
            return True
    return False
    
print(adjacent())


def adjacent2(grille):
    for _ in grille[colonne + ligne * taille][1]:
        print(_)
        if (c0lonne + l1gne * 3) == _:
            return True
    return False
""""""


def plateau_3(grille):
    print("     0   1   2\n   -------------\n 0",end='')
    for _ in range(taille):
        for __ in range(taille):
            print(" | "+str(grille[__+(_*(taille))][0]),end='')
        if _ == 2:
            print(" |\n   -------------\n",end='')
            break
        print(" |\n   -------------\n",_+1,end='')
"""
grille = {0:["-",(2,10)],    1:[" "],           2:["-",(0,4,7)],    3:[" "],           4:["-",(2,14)],
          5:[" "],           6:["-",(7,11)],    7:["-",(2,6,8)],    8:["-",(7,13)],    9:[" "],
         10:["-",(0,11,20)],11:["-",(6,10,16)],12:[" "],           13:["-",(8,14,18)],14:["-",(4,13,24)],
         15:[" "],          16:["-",(11,17)],  17:["-",(16,18,22)],18:["-",(13,17)],  19:[" "],
         20:["-",(10,22)],  21:[" "],          22:["-",(17,20,24)],23:[" "],          24:["-",(14,22)]}
"""
#Three Men's Morris#
if taille == 3:

    grille = {0:["-",(1,3,4)],1:["-",(0,2,4)],          2:["-",(1,4,5)],
              3:["-",(0,4,6)],4:["-",(0,1,2,3,5,6,7,8)],5:["-",(2,4,8)],
              6:["-",(3,4,7)],7:["-",(4,6,8)],          8:["-",(4,5,7)]}
    t = 0
    gagne = False
    while gagne == False:
        t += 1

        #Phase 1#
        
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
            while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent2(grille):
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                elif not adjacent2(grille):
                    print('Déplacez votre pion sur une case adjacente !')
                else:
                    print("Choisissez un emplacement libre !")
                c0lonne = input("N° de colonne ")
                l1gne = input("N° de ligne ")
            grille[c0lonne + l1gne * taille][0] = 'X'
            plateau_3(grille)
            joueur = 'X'

        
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
            while grille[c0lonne + l1gne * taille][0] != '-' or (colonne == c0lonne and ligne == l1gne) or not adjacent2(grille):
                if colonne == c0lonne and ligne == l1gne:
                    print("Vous devez déplacer votre pion !")
                else:
                    print("Choisissez un emplacement libre !")
                c0lonne = int(input("N° de colonne "))
                l1gne = int(input("N° de ligne "))
            grille[c0lonne + l1gne * taille][0] = 'O'
            plateau_3(grille)
            joueur = 'O'


t = (0,1,2,3)
'''
colonne = int(input())
ligne = int(input())
c0lonne = 1
l1gne = 1
grille[colonne + ligne * taille][0] = 'X'
'''
def adjacent():
    for _ in t:
        if _ == (colonne + ligne * 3):
            return True
    return False

print(adjacent())

def adjacent2():
    for _ in grille[colonne + ligne * taille][1]:
        if (c0lonne + ligne * 3) == grille[colonne + ligne * taille][1][0]:
            return True
    return False

