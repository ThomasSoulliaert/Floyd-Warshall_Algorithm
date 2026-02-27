import math

def charger_graphe(nom_fichier):
    """
    (2) & (3) Charge le graphe depuis un fichier texte en mémoire.
    Retourne le nombre de sommets et la matrice d'adjacence initiale.
    """
    try:
        with open(nom_fichier, 'r') as f:
            lignes = f.readlines()
            nb_sommets = int(lignes[0].strip())
            # Initialisation de la matrice avec l'infini
            matrice = [[float('inf')] * nb_sommets for _ in range(nb_sommets)]
            # Diagonale à 0
            for i in range(nb_sommets):
                matrice[i][i] = 0
            
            # Lecture des arcs (Lignes 3 à fin)
            for i in range(2, len(lignes)):
                donnees = lignes[i].split()
                if len(donnees) == 3:
                    u, v, poids = int(donnees[0]), int(donnees[1]), float(donnees[2])
                    matrice[u][v] = poids
            return nb_sommets, matrice
    except FileNotFoundError:
        print("Erreur : Fichier introuvable.")
        return None, None

def afficher_matrice(matrice, titre, nb_sommets):
    """
    (4) Affiche une matrice avec alignement et titres des colonnes.
    """
    print(f"\n--- {titre} ---")
    header = "    " + " ".join(f"{i:>5}" for i in range(nb_sommets))
    print(header)
    print("    " + "-" * (nb_sommets * 6))
    for i in range(nb_sommets):
        ligne = f"{i:<2} |"
        for j in range(nb_sommets):
            val = matrice[i][j]
            if val == float('inf'):
                ligne += f"{'inf':>6}"
            elif val == None:
                ligne += f"{'-':>6}"
            else:
                ligne += f"{int(val):>6}"
        print(ligne)

def floyd_warshall(nb_sommets, matrice_initiale):
    """
    (5) Exécute l'algorithme de Floyd-Warshall.
    L : Matrice des distances minimales
    P : Matrice des prédécesseurs pour reconstruire les chemins
    """
    # Initialisation de L (distances) et P (parents)
    L = [row[:] for row in matrice_initiale]
    P = [[None] * nb_sommets for _ in range(nb_sommets)]

    for i in range(nb_sommets):
        for j in range(nb_sommets):
            if i != j and L[i][j] != float('inf'):
                P[i][j] = i

    # Boucle principale (k est le sommet intermédiaire)
    for k in range(nb_sommets):
        print(f"\nIteration k = {k}")
        for i in range(nb_sommets):
            for j in range(nb_sommets):
                if L[i][k] + L[k][j] < L[i][j]:
                    L[i][j] = L[i][k] + L[k][j]
                    P[i][j] = P[k][j]
        
        # Affichage des matrices intermédiaires
        afficher_matrice(L, f"Matrice L (Distances) à l'étape {k}", nb_sommets)
        afficher_matrice(P, f"Matrice P (Prédécesseurs) à l'étape {k}", nb_sommets)

    return L, P

def detecter_circuit_absorbant(L, nb_sommets):
    """
    (6) Un circuit absorbant existe si un élément de la diagonale est négatif.
    """
    for i in range(nb_sommets):
        if L[i][i] < 0:
            return True
    return False

def reconstruire_chemin(P, depart, arrivee):
    """
    Reconstruit le chemin du sommet 'depart' à 'arrivee' en utilisant P.
    """
    if P[depart][arrivee] is None:
        return None
    chemin = [arrivee]
    while arrivee != depart:
        arrivee = P[depart][arrivee]
        if arrivee is None: return None
        chemin.append(arrivee)
    return chemin[::-1]

def menu():
    """
    (1) & (15) Boucle principale du programme.
    """
    while True:
        print("\n=== Recherche des plus courts chemins ===")
        nom_fichier = input("Entrez le nom du fichier graphe (ex: graphe1.txt) ou 'q' pour quitter : ")
        if nom_fichier.lower() == 'q': break
        
        nb_sommets, matrice = charger_graphe(nom_fichier)
        if matrice is None: continue

        afficher_matrice(matrice, "Matrice d'adjacence initiale", nb_sommets)
        
        L, P = floyd_warshall(nb_sommets, matrice)
        
        if detecter_circuit_absorbant(L, nb_sommets):
            print("\nATTENTION : Le graphe contient un circuit absorbant !")
        else:
            print("\nAucun circuit absorbant détecté.")
            # (7) Boucle d'interface pour les chemins
            while True:
                choix = input("\nVoulez-vous afficher un chemin ? (o/n) : ")
                if choix.lower() != 'o': break
                u = int(input("Sommet de départ ? : "))
                v = int(input("Sommet d'arrivée ? : "))
                
                if u < nb_sommets and v < nb_sommets:
                    chemin = reconstruire_chemin(P, u, v)
                    if chemin:
                        print(f"Chemin de {u} à {v} : {' -> '.join(map(str, chemin))}")
                        print(f"Valeur totale : {L[u][v]}")
                    else:
                        print(f"Il n'existe aucun chemin entre {u} et {v}.")
                else:
                    print("Sommets invalides.")

if __name__ == "__main__":
    menu()