from collections import defaultdict, deque

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(deque)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        
        # Build graph and degree counts
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1
        
        # Find starting node for Eulerian path
        start = pairs[0][0]
        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break
        
        result = []
        
        def dfs(node):
            while graph[node]:
                nxt = graph[node].popleft()
                dfs(nxt)
                result.append([node, nxt])
        
        dfs(start)
        return result[::-1]
