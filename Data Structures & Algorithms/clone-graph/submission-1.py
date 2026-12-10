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
        dic = {}
        def add(node):
            """
            link original node to newly created node
            dict[original_node] = newly_created_node
            """
            dic[node] = Node(val = node.val)


        def bfs(start):
            from collections import deque
            q = deque([start])
            visited = set()
            while q:
                curr = q.popleft()
                # add all neighbors to dic and queue
                if curr.neighbors:
                    for node in curr.neighbors:
                        if node not in dic:
                            add(node)
                        if node not in visited:
                            q.append(node)
                            visited.add(node)
                
                
                # make sure current_node in dic
                if curr not in dic:
                    add(curr)
                
                # add links to newly_created node of current_node
                dic[curr].neighbors = [dic[neighbor] for neighbor in curr.neighbors]

        bfs(node)
        return dic[node]
                



            