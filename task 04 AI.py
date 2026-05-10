"""
Task: 04 - Search and Optimization (BFS & DFS)
Student Name: Gideon
Date: May 2026
Description: Implements Breadth-First Search and Depth-First Search algorithms 
             to find and output the path from an initial node to a goal state.
"""

from collections import deque

# Sample Graph (Adjacency List)
# A represents the Initial Node, F represents the Goal State
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs_path(graph, start, goal):
    """Breadth-First Search: Explores layer by layer using a Queue."""
    # Queue stores tuples of (current_node, path_taken_so_far)
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        current_node, path = queue.popleft() # FIFO

        if current_node == goal:
            return path

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None # Goal not found

def dfs_path(graph, start, goal):
    """Depth-First Search: Explores as deep as possible using a Stack."""
    # Stack stores tuples of (current_node, path_taken_so_far)
    stack = [(start, [start])]
    visited = set()

    while stack:
        current_node, path = stack.pop() # LIFO

        if current_node == goal:
            return path

        if current_node not in visited:
            visited.add(current_node)
            
            # Add neighbors to stack (reversed to maintain left-to-right order)
            for neighbor in reversed(graph[current_node]):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
                    
    return None # Goal not found

# --- Execution Annotations ---
if __name__ == "__main__":
    initial_node = 'A'
    goal_state = 'F'
    
    print(f"Graph layout: {graph}")
    print(f"Initial Node: {initial_node} | Goal State: {goal_state}\n")

    # (i) Run Breadth First Search
    bfs_result = bfs_path(graph, initial_node, goal_state)
    print("--- (i) Breadth First Search (BFS) ---")
    print(f"Optimal Shortest Path found: {' -> '.join(bfs_result)}")

    # (ii) Run Depth First Search
    dfs_result = dfs_path(graph, initial_node, goal_state)
    print("\n--- (ii) Depth First Search (DFS) ---")
    print(f"Deep Exploration Path found: {' -> '.join(dfs_result)}")