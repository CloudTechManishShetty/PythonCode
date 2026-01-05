graph = {
    1: [2, 3],
    2: [4],
    3: [],
    4: []
}

visited = set()

def dfs(v):
    visited.add(v)
    print(v)
    for n in graph[v]:
        if n not in visited:
            dfs(n)

dfs(1)
