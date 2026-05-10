"""
Task: 02 - Constraint Satisfaction Program (Map Coloring)
Student Name: Gideon
Date: May 2026
Description: Solves the map coloring CSP for Australia and Nairobi Sub-counties 
             ensuring no adjacent regions share the same color.
"""

def is_valid(graph, node, color, color_assignment):
    """Check if the chosen color is valid for the given node."""
    for neighbor in graph[node]:
        if neighbor in color_assignment and color_assignment[neighbor] == color:
            return False
    return True

def solve_csp(graph, colors, node_list, color_assignment={}):
    """Recursive backtracking algorithm to assign colors."""
    if len(color_assignment) == len(node_list):
        return color_assignment # All nodes colored successfully

    # Select an unassigned node
    unassigned_nodes = [n for n in node_list if n not in color_assignment]
    current_node = unassigned_nodes[0]

    for color in colors:
        if is_valid(graph, current_node, color, color_assignment):
            color_assignment[current_node] = color
            
            result = solve_csp(graph, colors, node_list, color_assignment)
            if result:
                return result
            
            # Backtrack
            del color_assignment[current_node]
            
    return None # No solution found

# --- (a) Map of Australia ---
print("--- Australia Map Coloring ---")
australia_graph = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': [] # Tasmania is isolated
}
# Note: Prompt mentions 5 regions. If strict, use ['WA', 'NT', 'SA', 'Q', 'NSW']
australia_nodes = list(australia_graph.keys())
australia_colors = ['Red', 'Green', 'Blue']

aus_solution = solve_csp(australia_graph, australia_colors, australia_nodes, {})
print(f"Solution: {aus_solution}\n")

# --- (b) Map of Nairobi Sub-counties ---
print("--- Nairobi Sub-counties Coloring (Simulative Graph) ---")
# Simulative adjacency list for the 17 sub-counties
nairobi_graph = {
    'Westlands': ['Dagoretti North', 'Mathare', 'Starehe'],
    'Dagoretti North': ['Westlands', 'Dagoretti South', 'Kibra'],
    'Dagoretti South': ['Dagoretti North', 'Kibra', 'Langata'],
    'Langata': ['Dagoretti South', 'Kibra', 'Makadara'],
    'Kibra': ['Dagoretti North', 'Dagoretti South', 'Langata', 'Starehe'],
    'Roysambu': ['Kasarani', 'Ruaraka'],
    'Kasarani': ['Roysambu', 'Embakasi North'],
    'Ruaraka': ['Roysambu', 'Mathare', 'Embakasi North'],
    'Mathare': ['Westlands', 'Ruaraka', 'Starehe', 'Kamukunji'],
    'Starehe': ['Westlands', 'Kibra', 'Mathare', 'Kamukunji', 'Makadara'],
    'Kamukunji': ['Mathare', 'Starehe', 'Makadara'],
    'Makadara': ['Langata', 'Starehe', 'Kamukunji', 'Embakasi West', 'Embakasi South'],
    'Embakasi South': ['Makadara', 'Embakasi East'],
    'Embakasi North': ['Kasarani', 'Ruaraka', 'Embakasi Central'],
    'Embakasi Central': ['Embakasi North', 'Embakasi West', 'Embakasi East'],
    'Embakasi West': ['Makadara', 'Embakasi Central', 'Embakasi East'],
    'Embakasi East': ['Embakasi South', 'Embakasi Central', 'Embakasi West']
}
nairobi_nodes = list(nairobi_graph.keys())
# Using the standard 4 colors which is the mathematical minimum for complex planar graphs
nairobi_colors = ['Red', 'Green', 'Blue', 'Yellow'] 

nbi_solution = solve_csp(nairobi_graph, nairobi_colors, nairobi_nodes, {})
if nbi_solution:
    print(f"Successfully colored {len(nairobi_nodes)} sub-counties with {len(set(nbi_solution.values()))} colors:")
    for county, color in nbi_solution.items():
        print(f"  {county}: {color}")
else:
    print("Could not find a valid coloring configuration.")