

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