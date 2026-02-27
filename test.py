
def afficher_matrice(matrice, n, titre):
    """Question 4 : Affichage de la matrice correspondant au graphe"""
    print(f"\n{titre}")
    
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
