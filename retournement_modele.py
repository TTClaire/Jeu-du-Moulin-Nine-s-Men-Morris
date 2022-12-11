def init_plateau(taille):
    plateau = []
    for _ in range(taille):
        plateau.append([False] * taille)
    return plateau

def gagne(plateau):
    for ligne in plateau:
        for case in ligne:
            if not case:
                return False
    return True

def voisines(i,  j, taille):
    cases = []
    if i > 0:
        cases.append((i-1, j))
    if j > 0:
        cases.append((i, j-1))
    if i < taille-1:
        cases.append((i+1, j))
    if j < taille-1:
        cases.append((i, j+1))
    return cases

def inverse(plateau, i, j):
    cases = voisines(i, j, len(plateau))
    cases.append((i, j))
    for vi, vj in cases:
        plateau[vi][vj] = not plateau[vi][vj]

def affiche_plateau(plateau):
    for ligne in plateau:
        for case in ligne:
            if case:
                print('O', end=' ')
            else:
                print('.', end=' ')
        print()

if __name__ == '__main__':
    taille = int(input('taille: '))
    plateau = init_plateau(taille)
    while not gagne(plateau):
        affiche_plateau(plateau)
        i = int(input('ligne: '))
        j = int(input('colonne: '))
        inverse(plateau, i, j)
    affiche_plateau(plateau)
    print('Gagné !')

