import math
import os

def charger_graphe(num_graphe):
    """(2) Le graphe est ensuite chargé en mémoire à partir de sa description contenue dans un fichier au format « texte ». Voir annexe."""
    # Lit un graphe depuis un fichier .txt et retourne sa matrice d'adjacence.

    # On cherche le fichier dans le dossier 'graph/' comme sur ta capture
    
    try:
        nom_fichier = f"graphes/{num_graphe}.txt"
        with open(nom_fichier, 'r') as f:
            lignes = f.readlines()
            nb_sommets = int(lignes[0].strip())
            
            # Ligne 1 : Nombre de sommets
            nb_sommets = int(lignes[0].strip())

            # Initialisation de la matrice avec l'infini et 0 sur la diagonale
            # Initialisation de la matrice de valeurs en mémoire [cite: 21, 22]
            matrice = [[math.inf] * nb_sommets for _ in range(nb_sommets)]
            for i in range(nb_sommets):
                matrice[i][i] = 0 # Distance d'un sommet à lui-même
            
            # Lecture des arcs (Lignes 3+) 
            for ligne in lignes[2:]:
                colonnes = ligne.split()
                if len(colonnes) == 3:
                    u, v, poids = int(colonnes[0]), int(colonnes[1]), int(colonnes[2])
                    # On place le poids dans la matrice
                    matrice[u][v] = poids
            return matrice, nb_sommets
        
        """(3) Le graphe « lu » est stocké dans des structures de données. A partir de ce stade, votre programme ne doit en aucun cas accéder une seconde fois au fichier : seule la représentation en mémoire est utilisée."""
        print(f"\n[SUCCÈS] Le graphe {num_graphe} a été chargé en mémoire.")

    except FileNotFoundError:
        print(f"[ERREUR] Le graphe {num_graphe} est introuvable.")
        return None, None

def afficher_matrice(matrice, nb_sommets, titre):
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


def floyd_warshall(matrice, n):
    """Question 5 : Algorithme de Floyd-Warshall"""
    # L = Valeurs (Distances), P = Prédécesseurs pour les chemins
    L = [row[:] for row in matrice]
    P = [[None] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if i != j and L[i][j] != float('inf'):
                P[i][j] = i

    for k in range(n):
        print(f"\n>>> Étape intermédiaire : Sommet k = {k}")
        for i in range(n):
            for j in range(n):
                if L[i][k] + L[k][j] < L[i][j]:
                    L[i][j] = L[i][k] + L[k][j]
                    P[i][j] = P[k][j] # Mise à jour du prédécesseur
        
        # Affichage des matrices L et P à chaque itération 
        afficher_matrice(L, n, f"Matrice L (Distances à k={k})")
        afficher_matrice(P, n, f"Matrice P (Prédécesseurs à k={k})")
    
    return L, P


def detecter_circuit_absorbant(L, nb_sommets):
    for i in range(nb_sommets):
        if L[i][i] < 0:
            return True
    return False


def obtenir_chemin(P, depart, arrivee):
    if P[depart][arrivee] is None:
        return None
    chemin = [arrivee]
    while arrivee != depart:
        arrivee = P[depart][arrivee]
        if arrivee is None: return None
        chemin.append(arrivee)
    return chemin[::-1]