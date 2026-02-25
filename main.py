import os
# On importe la fonction de lecture depuis ton fichier test.py
from functions import *

def main():
    # Boucle principale : permet d'exécuter le traitement sur une suite de graphes [cite: 15]
    # sans avoir à relancer le programme lors de la soutenance [cite: 16]
    while True:
        print("\n=== SÉLECTION DU GRAPHE ===")
        
        # (1) L'utilisateur indique le graphe à analyser par son numéro 
        choice = input("Entrez le numéro du graphe à analyser (ou 'q' pour quitter) : ")

        if choice.lower() == 'q':
            print("Arrêt du programme.")
            break

        # (2) Construction du nom du fichier au format « texte » [cite: 19]
        # Exemple : si l'utilisateur tape 1, on cherche le graphe "1.txt"
        filename = f"graph/{choice}.txt"

        if os.path.exists(filename):
            # Appel de ta fonction pour charger le graphe en mémoire [cite: 19, 21]
            # À partir de là, le programme n'accédera plus au fichier [cite: 22]           
            num_vertices, num_arcs, matrix = get_graph_from_file(filename)
            
            display_matrix(matrix)
            if matrix is not None:
                print(f"\n[SUCCÈS] Le graphe {choice} a été chargé en mémoire.")
        else:
            print(f"[ERREUR] Le fichier '{filename}' n'a pas été trouvé.")

if __name__ == "__main__":
    main()