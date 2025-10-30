
graph = {}
def insert_node():
    node = input("Enter node name: ")
    neighbors = input(f"Enter neighbors of {node} (comma-separated): ").split(',')
    graph[node] = [n.strip() for n in neighbors if n.strip()]

def dfs(node, visited=None):
    if visited is None:
        visited = set()
    if node not in visited:
        print(node)
        visited.add(node)
        for neighbor in graph.get(node, []):
            dfs(neighbor, visited)

def show_graph():
    start = input("Enter starting node for DFS: ")
    print("DFS Traversal:")
    dfs(start)


while True:
    print("\n--- Graph Menu ---")
    print("1. Insert Node")
    print("2. Show DFS Traversal")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        insert_node()
    elif choice == '2':
        show_graph()
    elif choice == '3':
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")