def prim(graph):
    n = len(graph)
    INF = float('inf')

    key = [INF] * n
    parent = [-1] * n
    visited = [False] * n

    key[0] = 0

    for _ in range(n):
        u = min(
            (key[i], i)
            for i in range(n)
            if not visited[i]
        )[1]

        visited[u] = True

        for v in range(n):
            if graph[u][v] and not visited[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    mst = [
        (parent[v], v, graph[parent[v]][v])
        for v in range(1, n)
    ]

    return mst, sum(weight for _, _, weight in mst)


def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]


def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)

    if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y

    elif rank[root_x] > rank[root_y]:
        parent[root_y] = root_x

    else:
        parent[root_y] = root_x
        rank[root_x] += 1


def kruskal(n, edges):
    edges = sorted(edges, key=lambda edge: edge[2])

    parent = list(range(n))
    rank = [0] * n

    mst = []
    cost = 0

    for u, v, weight in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, weight))
            cost += weight

    return mst, cost


# Main program
n = 5

edges = [
    (0, 1, 2),
    (0, 3, 6),
    (1, 2, 3),
    (1, 3, 8),
    (1, 4, 5),
    (2, 4, 7),
    (3, 4, 9)
]

# Create adjacency matrix
graph = [[0] * n for _ in range(n)]

for u, v, weight in edges:
    graph[u][v] = weight
    graph[v][u] = weight

print("Edges (u, v, weight):", edges)

# Prim's Algorithm
mst, cost = prim(graph)

print("\n(i) Prim's MST edges:")

for u, v, weight in mst:
    print(f"{u} - {v} : {weight}")

print("Total cost =", cost)


# Kruskal's Algorithm
mst, cost = kruskal(n, edges)

print("\n(ii) Kruskal's MST edges:")

for u, v, weight in mst:
    print(f"{u} - {v} : {weight}")

print("Total cost =", cost)
