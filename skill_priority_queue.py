import heapq


class SkillPriorityQueue:
    """Priority Queue data structure to rank skills by importance"""

    def __init__(self):
        self.heap = []

    def add_skill(self, skill_name, priority):
        # Negative priority for max heap behavior
        heapq.heappush(self.heap, (-priority, skill_name))

    def get_top_skills(self, n=5):
        temp = []
        result = []
        for _ in range(min(n, len(self.heap))):
            if self.heap:
                priority, skill = heapq.heappop(self.heap)
                result.append((skill, -priority))
                temp.append((priority, skill))

        # Restore heap
        for item in temp:
            heapq.heappush(self.heap, item)

        return result
