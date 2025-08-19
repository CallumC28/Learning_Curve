# Class representing a graph
class Graph:
    def __init__(self):
        # Initialize an empty adjacency list
        self.adjacency_list = {}

    # Function to add an edge to the graph
    def add_edge(self, vertex, edge):
        # If the vertex is not already in the adjacency list, add it
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []
        # Add the edge to the adjacency list
        self.adjacency_list[vertex].append(edge)

    # Function to perform Depth-First Search
    def dfs(self, start_vertex, visited=None):
        # Initialize visited list if not provided
        if visited is None:
            visited = set()
        # Mark the current vertex as visited
        visited.add(start_vertex)
        print(start_vertex, end=' ')
        # Recursively visit all adjacent vertices that have not been visited
        for neighbor in self.adjacency_list[start_vertex]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)

    # Function to visualize the graph
    def visualize_graph(self):
        print("Graph:")
        for vertex, edges in self.adjacency_list.items():
            print(f"{vertex} -> {' -> '.join(map(str, edges))}")

# Example graph
graph = Graph()
graph.add_edge(0, 1)
graph.add_edge(0, 2)
graph.add_edge(1, 2)
graph.add_edge(2, 0)
graph.add_edge(2, 3)
graph.add_edge(3, 3)

# Visualize the graph
graph.visualize_graph()

# Perform Depth-First Search starting from vertex 2
print("\nDepth-First Search:")
graph.dfs(2)
