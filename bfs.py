from collections import deque

def bfs(graph, start):
    q = deque()
    vis = set()

    q.append(start)
    vis.add(start)

    while q:
        node = q.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in vis:
                q.append(neighbour)
                vis.add(neighbour)


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

bfs(graph, 0)