from constants import GREEN, LIGHT_BLUE, GOLD, RED


class ProfileHashMap:
    """Hash Map data structure to store profile choices with scores"""

    def __init__(self):
        self.profile = {}
        self.total_score = 0

    def add_choice(self, category, choice_name, score):
        self.profile[category] = {"name": choice_name, "score": score}
        self.calculate_total_score()

    def calculate_total_score(self):
        self.total_score = sum(item["score"] for item in self.profile.values())

    def get_rating(self):
        if self.total_score >= 400:
            return "Excellent", GREEN
        elif self.total_score >= 300:
            return "Good", LIGHT_BLUE
        elif self.total_score >= 200:
            return "Average", GOLD
        else:
            return "Needs Improvement", RED
