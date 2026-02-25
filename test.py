import math
import os

def afficher_matrice(matrice, n, titre):
    """Affiche une matrice avec alignement des colonnes et sommets."""
    print(f"\n--- {titre} ---")
    # En-tête des colonnes
    en_tete = "     " + " ".join(f"{i:4}" for i in range(n))
    print(en_tete)
    print("    " + "-" * (len(en_tete) - 4))
    
    for i in range(n):
        ligne_str = f"{i:2} |"
        for j in range(n):
            val = matrice[i][j]
            # Affichage de 'inf' pour math.inf ou 'None' pour la matrice P
            if val == math.inf or val is None:
                txt = "inf" if val == math.inf else "-"
            else:
                txt = str(val)
            ligne_str += f"{txt:5}"
        print(ligne_str)

def charger_graphe(num_graphe):
    """Charge le graphe depuis un fichier texte[cite: 18, 19, 21]."""
    # On cherche le fichier dans le dossier 'graph/' comme sur ta capture
    nom_fichier = f"graph/graphe{num_graphe}.txt"
    if not os.path.exists(nom_fichier):
        # Repli sur le dossier courant si 'graph/' n'existe pas
        nom_fichier = f"graphe{num_graphe}.txt"

    try:
        with open(nom_fichier, 'r') as f:
            lignes = f.readlines()
            nb_sommets = int(lignes[0].strip()) # Ligne 1 [cite: 102]
            
            # Initialisation de la matrice de valeurs en mémoire [cite: 21, 22]
            matrice = [[math.inf] * nb_sommets for _ in range(nb_sommets)]
            for i in range(nb_sommets):
                matrice[i][i] = 0 # Distance d'un sommet à lui-même
            
            # Lecture des arcs (Lignes 3+) [cite: 104]
            for ligne in lignes[2:]:
                colonnes = ligne.split()
                if len(colonnes) == 3:
                    u, v, poids = int(colonnes[0]), int(colonnes[1]), int(colonnes[2])
                    matrice[u][v] = poids
            return matrice, nb_sommets
    except FileNotFoundError:
        print(f"Erreur : Le fichier pour le graphe {num_graphe} est introuvable.")
        return None, 0

def floyd_warshall(matrice, n):
    """Algorithme de Floyd-Warshall avec affichage des étapes[cite: 14, 25]."""
    # L = Valeurs (Distances), P = Prédécesseurs pour les chemins
    L = [row[:] for row in matrice]
    P = [[None if i == j or matrice[i][j] == math.inf else i for j in range(n)] for i in range(n)]

    for k in range(n):
        print(f"\n>>> ÉTAPE INTERMÉDIAIRE : Sommet k = {k}")
        for i in range(n):
            for j in range(n):
                if L[i][k] + L[k][j] < L[i][j]:
                    L[i][j] = L[i][k] + L[k][j]
                    P[i][j] = P[k][j] # Mise à jour du prédécesseur
        
        # Affichage des matrices L et P à chaque itération 
        afficher_matrice(L, n, f"Matrice L (Distances à k={k})")
        afficher_matrice(P, n, f"Matrice P (Prédécesseurs à k={k})")
    
    return L, P

def obtenir_chemin(P, start, end):
    """Reconstruit le chemin à partir de la matrice P."""
    if P[start][end] is None and start != end:
        return None
    chemin = [end]
    while end != start:
        end = P[start][end]
        if end is None: return None
        chemin.insert(0, end)
    return chemin

def main():
    """Boucle principale du programme[cite: 15]."""
    print("=== PROJET THÉORIE DES GRAPHES : FLOYD-WARSHALL ===")
    
    while True:
        choix = input("\nEntrez le numéro du graphe (ex: 1) ou 'q' pour quitter : ")
        if choix.lower() == 'q':
            break
        
        matrice, n = charger_graphe(choix)
        if matrice is not None:
            # 1. Affichage du graphe initial [cite: 23]
            afficher_matrice(matrice, n, "Matrice d'adjacence initiale")
            
            # 2. Exécution de l'algorithme [cite: 14]
            L_final, P_final = floyd_warshall(matrice, n)
            
            # 3. Vérification de circuit absorbant 
            absorbant = any(L_final[i][i] < 0 for i in range(n))
            if absorbant:
                print("\n⚠️ Résultat : Le graphe contient un circuit absorbant.")
            else:
                print("\n✅ Résultat : Aucun circuit absorbant détecté.")
                
                # 4. Menu interactif pour les chemins [cite: 29, 30, 32]
                while True:
                    rep = input("\nVoulez-vous afficher un chemin ? (o/n) : ").lower()
                    if rep != 'o': break
                    
                    try:
                        dep = int(input("Sommet de départ ? "))
                        arr = int(input("Sommet d'arrivée ? "))
                        
                        dist = L_final[dep][arr]
                        if dist == math.inf:
                            print(f"Aucun chemin n'existe entre {dep} et {arr}.")
                        else:
                            chemin = obtenir_chemin(P_final, dep, arr)
                            print(f"Valeur du chemin : {dist}")
                            print(f"Chemin : {' -> '.join(map(str, chemin))}")
                    except (ValueError, IndexError):
                        print("Erreur : Sommets invalides (doivent être entre 0 et n-1).")

if __name__ == "__main__":
    main()