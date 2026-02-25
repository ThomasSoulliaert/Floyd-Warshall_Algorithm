import math

def get_graph_from_file(file_path):
    """
    Lit un graphe depuis un fichier .txt et retourne sa matrice d'adjacence.
    """
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            
            # Ligne 1 : Nombre de sommets
            num_vertices = int(lines[0].strip())

            # Ligne 2 : Nombre d'arcs
            num_arcs = int(lines[1].strip())
            
            # Initialisation de la matrice avec l'infini et 0 sur la diagonale
            matrix = [[math.inf] * num_vertices for _ in range(num_vertices)]
            for i in range(num_vertices):
                matrix[i][i] = 0
            
            # Lecture des arcs à partir de la ligne 3
            # On ignore la ligne 2 (nombre d'arcs) pour le remplissage
            for line in lines[2:]:
                parts = line.split()
                if len(parts) == 3:
                    u, v, weight = map(int, parts)
                    # On place le poids dans la matrice
                    matrix[u][v] = weight
                    
            return num_vertices, num_arcs, matrix
            # Question 2 & 3
        
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return None, 0

#renvoyer aussi sommets et arcs


def display_matrix(matrix):
    """Affiche une matrice avec alignement (Exigence : [cite: 24])"""
    header = "   ".join(f"{i:4}" for i in range(len(matrix)))
    print(header)
    print("    " + "-" * (len(header) - 4))
    for i in range(len(matrix)):
        row = f"{i:2} |"
        for j in range(len(matrix)):
            val = matrix[i][j]
            txt = "inf" if val == math.inf else str(val)
            row += f"{txt:5}"
        print(row)


#display_matrix(get_matrix_from_file('graph/1.txt'))









def floyd_warshall(num_vertices, distances):
    infinity = math.inf
    
    # Initialize the predecessors matrix and node labels
    predecessors = [[None] * num_vertices for _ in range(num_vertices)]
    node_labels = [chr(65 + i) for i in range(num_vertices)] # Uses 'A', 'B', 'C'...
    
    # Initial setup for predecessors
    for i in range(num_vertices):
        for j in range(num_vertices):
            if i != j and distances[i][j] != infinity:
                predecessors[i][j] = node_labels[i]
                
    # Main algorithm loop (Triple loop)
    for k in range(num_vertices):
        for i in range(num_vertices):
            for j in range(num_vertices):
                if distances[i][k] + distances[k][j] < distances[i][j]:
                    distances[i][j] = distances[i][k] + distances[k][j]
                    predecessors[i][j] = predecessors[k][j]
                    
    # Detection of negative cycles
    for i in range(num_vertices):
        if distances[i][i] < 0:
            print("Negative cycle detected.")
            return None, None
            
    return distances, predecessors

# Test rapide avec le fichier d'exemple
# adj_matrix, n = get_matrix_from_file("graph/test.txt")

# Test based on the graph in image_15973d.png (4 vertices, 5 edges)
# Edges: (3,1,25), (1,0,12), (2,0,-25), (0,1,0), (2,1,7)
#final_distances, final_preds = floyd_warshall(4, [[0, 0, math.inf, math.inf], [12, 0, math.inf, math.inf], [-25, 7, 0, math.inf], [math.inf, 25, math.inf, 0]])
#print(f"Distances: {final_distances}")