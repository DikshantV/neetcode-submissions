class Graph:
    
    def __init__(self):
        self.adj_list = {}

    def addEdge(self, src: int, dst: int) -> None:
        # If src or dst doesn't exist, add them
        if src not in self.adj_list:
            self.adj_list[src] = set()
        if dst not in self.adj_list:
            self.adj_list[dst] = set()
        
        # Add edge if not already exists
        self.adj_list[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        # Check if src or dst exist in graph
        if src not in self.adj_list or dst not in self.adj_list:
            return False
        
        # Remove the edge
        self.adj_list[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        visited = set()
        q = deque([src])

        while q:
            curr = q.popleft()

            if curr == dst:
                return True

            visited.add(curr)

            for neighbor in self.adj_list.get(curr, []):
                if neighbor not in visited:
                    q.append(neighbor)
                    visited.add(neighbor)
        return False