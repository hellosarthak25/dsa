
from collections import deque

class Solution:
    def detect(self, src, adj, visited):
        visited[src] = 1
        q = deque()
        q.append((src, -1))

        while q:
            node = q[0][0]
            parent = q[0][1]
            q.popleft()

            for adjnode in adj[node]:
                if visited[adjnode] == 0:
                    visited[adjnode] = 1
                    q.append((adjnode, node))

                elif adjnode != parent:
                    return True

        return False

    def isCycle(self, adj: list) -> bool:
        n = len(adj)
        visited = [0] * n

        for i in range(n):
            if visited[i] == 0:
                if self.detect(i, adj, visited):
                    return True

        return False
