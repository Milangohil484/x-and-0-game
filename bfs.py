from queue import Queue

graph = {}

def insert_node():
    node = input("Enter node name: ")
    neighbors = input(f"Enter neighbors of {node} (comma-separated): ").split(',')
    graph[node] = [n.strip() for n in neighbors if n.strip()]

def bfs(start):
    visited = set()
    q = Queue()
    q.put(start)

    while not q.empty():
        node = q.get()
        if node not in visited:
            print(node)
            visited.add(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    q.put(neighbor)

def show_graph():
    start = input("Enter starting node for BFS: ")
    print("BFS Traversal:")
    bfs(start)


while True:
    print("\n--- Graph Menu ---")
    print("1. Insert Node")
    print("2. Show BFS Traversal")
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