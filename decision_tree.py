class DecisionNode:
    """Node in the decision tree"""

    def __init__(self, category, choice):
        self.category = category
        self.choice = choice
        self.left = None
        self.right = None


class DecisionTree:
    """Binary Tree data structure to track decision path"""

    def __init__(self):
        self.root = None
        self.current = None

    def add_decision(self, category, choice):
        new_node = DecisionNode(category, choice)
        if not self.root:
            self.root = new_node
        self.current = new_node
