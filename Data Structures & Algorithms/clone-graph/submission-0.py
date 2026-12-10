"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        from collections import deque
        q = deque([node])
        visited = set()
        map = {}
        def bfs(node):
            if node not in visited:
                visited.add(node)
                map[node.val] = [neighbor.val for neighbor in node.neighbors]
            if node.neighbors:
                for next in node.neighbors:
                    if next not in visited:
                        q.append(next)
            

        def clone(map):
            list = []
            for i in range(1, len(map)+1):
                list.append(Node(val = i))
            for i in range(1, len(map)+1):
                list[i-1].neighbors = [list[j-1] for j in map[i]]
            
            return list[0]
        
        while q:
            bfs(q.popleft())
        
        return clone(map)
        


            



