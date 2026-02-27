from fonctions import *

def main():
    # Boucle principale : permet d'exécuter le traitement sur une suite de graphes [cite: 15]
    # sans avoir à relancer le programme lors de la soutenance [cite: 16]
    print("--- Projet Théorie des graphes : Algorithme de Floyd-Warshall ---")
    
    while True:
        """(1) Dans un premier temps, l’utilisateur indique le graphe à analyser. Les graphes seront identifiés par des numéros.""" 
        choix = input("\nEntrez le numéro du graphe (exemple : 1) ou 'q' pour quitter : ")
        
        if choix.lower() == 'q':
            print("[STOP] Arrêt du programme.")
            break
        
        matrice, n = charger_graphe(choix)
        if matrice is not None:
            """(4) Le graphe est ensuite affiché à l’écran sous forme matricielle : une matrice de valeurs. Faites très attention à la lisibilité de cet affichage, notamment l’alignement des colonnes et l’identification des sommets (titres des lignes et colonnes)."""
            afficher_matrice(matrice, n, "Matrice d'adjacence initiale")

            """(5) L’algorithme de Floyd-Warshall est exécuté. Les valeurs intermédiaires des données de l’algorithme (matrices habituellement nommées ‘L’ et ‘P’) sont affichées."""
            while True:
                choix2 = input("\nVoulez-vous appliquer l'algorithme de Floyd-Warshall ? (o/n) : ").lower()
                if choix2 == 'n':
                    print("Retour au menu principal.")
                    break
                
                elif choix2 == 'o':
                    L, P = floyd_warshall(matrice, n)
                    afficher_matrice(L, n, 'Matrice finale L = Distances')
                    afficher_matrice(P, n, 'Matrice finale P = Prédécesseurs')
                    
                    """(6) A la lecture du résultat de l’algorithme, votre programme indique si le graphe contient au moins un circuit absorbant."""
                    if detecter_circuit_absorbant(L, n):
                        print("\nRésultat : Le graphe contient un circuit absorbant.")
                    
                    else:
                        """(7) Si aucun circuit absorbant n’est présent, le dernier traitement consiste à afficher les chemins de valeurs minimales. Vous pouvez les afficher tous, ou prévoir une boucle d’interface avec l’utilisateur : """
                        print("\nRésultat : Aucun circuit absorbant détecté.")
                        
                        while True:
                            choix3 = input("\nVoulez-vous afficher un chemin ? (o/n) : ").lower()

                            if choix3 == 'n':
                                print("Fin de l'affichage des chemins.")
                                break
                            
                            elif choix3 == 'o':
                                try:
                                    dep = int(input("Sommet de départ ? "))
                                    arr = int(input("Sommet d'arrivée ? "))
                                    
                                    dist = L[dep][arr]
                                    if dist == math.inf:
                                        print(f"Aucun chemin n'existe entre {dep} et {arr}.")
                                    else:
                                        chemin = obtenir_chemin(P, dep, arr)
                                        print(f"Valeur du chemin : {dist}")
                                        print(f"Chemin : {' -> '.join(map(str, chemin))}")
                                except (ValueError, IndexError):
                                    print("Erreur : Sommets invalides (doivent être entre 0 et n-1).")
                                    
                            else:
                                print("Je n'ai pas compris votre réponse.")
                        break
                
                else:
                    print("Je n'ai pas compris votre réponse.")


if __name__ == "__main__":
    main()