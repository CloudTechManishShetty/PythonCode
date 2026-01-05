from collections import deque

def bfs(start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        v = queue.popleft()
        print(v)
        for n in graph[v]:
            if n not in visited:
                visited.add(n)
                queue.append(n)

bfs(1)
