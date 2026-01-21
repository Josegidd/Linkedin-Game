from collections import defaultdict


class ProfileGraph:
    """Graph data structure for profile component connections (adjacency list)"""

    def __init__(self):
        self.graph = defaultdict(list)

    def add_connection(self, component1, component2, weight):
        self.graph[component1].append((component2, weight))
        self.graph[component2].append((component1, weight))

    def get_synergy_score(self):
        # Calculate synergy between connected components
        total_synergy = 0
        visited = set()
        for node in self.graph:
            for neighbor, weight in self.graph[node]:
                edge = tuple(sorted([node, neighbor]))
                if edge not in visited:
                    total_synergy += weight
                    visited.add(edge)
        return total_synergy
