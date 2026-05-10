"""
NAME:Gideon Gikuma
ID:CIT-223-009/2024
CAT 1 Question 1(b)
"""
import heapq

def a_star_search(graph, start, goal, heuristics):
    """
    A* Search Algorithm to find the optimal path from start to goal.
    graph: Adjacency list with actual costs (g) -> {node: {neighbor: cost}}
    heuristics: Dictionary of heuristic values (h) -> {node: h_value}
    """
    # Priority queue stores tuples of (f_score, current_node)
    open_set = []
    heapq.heappush(open_set, (0 + heuristics[start], start))
    
    # Dictionary to keep track of the path
    came_from = {}
    
    # Dictionary to keep track of the exact cost from start to a node (g_score)
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0
    
    while open_set:
        # Get the node with the lowest f_score
        current_f, current_node = heapq.heappop(open_set)
        
        # If we reached the goal, reconstruct and return the path
        if current_node == goal:
            path = []
            while current_node in came_from:
                path.append(current_node)
                current_node = came_from[current_node]
            path.append(start)
            return path[::-1], g_score[goal] # Return reversed path and total cost
            
        # Explore neighbors
        for neighbor, cost in graph[current_node].items():
            # Calculate tentative g_score
            tentative_g_score = g_score[current_node] + cost
            
            # If a shorter path to the neighbor is found
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current_node
                g_score[neighbor] = tentative_g_score
                # f(n) = g(n) + h(n)
                f_score = tentative_g_score + heuristics[neighbor]
                heapq.heappush(open_set, (f_score, neighbor))
                
    return None, float('inf') # Return None if no path exists

# --- Example Usage ---
# Graph representing path costs (g)
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

# Heuristic values to the goal 'D' (h)
heuristics = {
    'A': 6,
    'B': 4,
    'C': 1,
    'D': 0
}

path, cost = a_star_search(graph, 'A', 'D', heuristics)
print(f"Optimal Path: {path}")
print(f"Total Resource Cost: {cost}")