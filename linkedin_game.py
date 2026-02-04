import pygame
import random
import constants
from game_state import GameState
from button import Button
from profile_hashmap import ProfileHashMap
from skill_priority_queue import SkillPriorityQueue
from decision_tree import DecisionTree
from profile_graph import ProfileGraph
from profile_picture import ProfilePictureSelector
from name_input import NameInput


class LinkedInGame:
    """Main game class that handles game logic and rendering"""

    def __init__(self, win):
        self.win = win
        self.state = GameState.MENU
        self.profile = ProfileHashMap()
        self.skill_queue = SkillPriorityQueue()
        self.decision_tree = DecisionTree()
        self.profile_graph = ProfileGraph()
        self.selected_skills = []
        self.clock = pygame.time.Clock()
        self.running = True
        self.profile_picture_selector = ProfilePictureSelector()
        self.name_input = NameInput()

        # Initialize buttons for each stage
        self.menu_button = Button(constants.WIDTH//2 - 100, constants.HEIGHT//2, 200, 60, "Start Game", constants.BLUE)
        self.create_choice_buttons()

    def create_choice_buttons(self):
        self.photo_buttons = self.create_buttons(constants.PHOTO_CHOICES)
        self.headline_buttons = self.create_buttons(constants.HEADLINE_CHOICES)
        self.bio_buttons = self.create_buttons(constants.BIO_CHOICES)
        self.skill_buttons = self.create_skill_buttons()
        self.next_button = Button(constants.WIDTH - 150, constants.HEIGHT - 80, 120, 50, "Next", constants.GREEN)
        self.finish_button = Button(constants.WIDTH - 150, constants.HEIGHT - 80, 120, 50, "Finish", constants.GOLD)
        self.restart_button = Button(constants.WIDTH//2 - 100, constants.HEIGHT - 100, 200, 60, "Restart Game", constants.BLUE)

    def create_buttons(self, choices):
        buttons = []
        start_y = 180
        for i, choice in enumerate(choices):
            button = Button(100, start_y + i * 100, 800, 70, choice["name"], choice["color"], constants.WHITE)
            button.choice_data = choice
            buttons.append(button)
        return buttons

    def create_skill_buttons(self):
        buttons = []
        start_x, start_y = 100, 180
        cols = 2
        for i, (skill, priority) in enumerate(constants.AVAILABLE_SKILLS):
            row, col = divmod(i, cols)
            x = start_x + col * 400
            y = start_y + row * 60
            button = Button(x, y, 350, 50, skill, constants.GRAY, constants.BLACK)
            button.skill = skill
            button.priority = priority
            button.selected = False
            buttons.append(button)
        return buttons

    def draw_menu(self):
        self.win.fill(constants.WHITE)

        # Title
        title = constants.TITLE_FONT.render("LinkedIn Profile Builder", True, constants.BLUE)
        self.win.blit(title, (constants.WIDTH//2 - title.get_width()//2, 100))

        # Instructions
        instructions = [
            "Build your perfect LinkedIn profile!",
            "Choose wisely to maximize your profile score.",
            "Use Data Structures & Algorithms to succeed!"
        ]

        for i, text in enumerate(instructions):
            text_surface = constants.TEXT_FONT.render(text, True, constants.BLACK)
            self.win.blit(text_surface, (constants.WIDTH//2 - text_surface.get_width()//2, 250 + i * 40))

        self.menu_button.draw(self.win)

    def draw_choice_stage(self, title, buttons, category):
        self.win.fill(constants.WHITE)

        # Title
        title_surface = constants.HEADING_FONT.render(title, True, constants.BLUE)
        self.win.blit(title_surface, (constants.WIDTH//2 - title_surface.get_width()//2, 30))

        # Score display
        score_text = f"Current Score: {self.profile.total_score}"
        score_surface = constants.TEXT_FONT.render(score_text, True, constants.BLACK)
        self.win.blit(score_surface, (20, 100))

        # Buttons
        for button in buttons:
            button.draw(self.win)

            # Show score and description on hover
            if button.hover:
                score_text = f"+{button.choice_data['score']} pts"
                desc_text = button.choice_data['desc']

                score_surf = constants.SMALL_FONT.render(score_text, True, constants.GREEN)
                desc_surf = constants.SMALL_FONT.render(desc_text, True, constants.DARK_GRAY)

                self.win.blit(score_surf, (button.rect.right + 20, button.rect.centery - 15))
                self.win.blit(desc_surf, (button.rect.right + 20, button.rect.centery + 5))

    def draw_skills_stage(self):
        self.win.fill(constants.WHITE)

        # Title
        title_surface = constants.HEADING_FONT.render("Choose Your Top Skills (Select 5)", True, constants.BLUE)
        self.win.blit(title_surface, (constants.WIDTH//2 - title_surface.get_width()//2, 30))

        # Instructions
        instr = f"Selected: {len(self.selected_skills)}/5"
        instr_surface = constants.TEXT_FONT.render(instr, True, constants.BLACK)
        self.win.blit(instr_surface, (20, 100))

        # Score
        score_text = f"Current Score: {self.profile.total_score}"
        score_surface = constants.TEXT_FONT.render(score_text, True, constants.BLACK)
        self.win.blit(score_surface, (constants.WIDTH - 250, 100))

        # Buttons
        for button in self.skill_buttons:
            if button.selected:
                button.color = constants.GREEN
            else:
                button.color = constants.GRAY
            button.draw(self.win)

            # Show priority on hover
            if button.hover:
                priority_text = f"Value: {button.priority} pts"
                priority_surf = constants.SMALL_FONT.render(priority_text, True, constants.BLUE)
                self.win.blit(priority_surf, (button.rect.centerx - priority_surf.get_width()//2,
                                        button.rect.bottom + 5))

        # Finish button
        if len(self.selected_skills) == 5:
            self.finish_button.draw(self.win)

    def draw_results(self):
        self.win.fill(constants.WHITE)

        # Title
        title = constants.HEADING_FONT.render("Your LinkedIn Profile Results", True, constants.BLUE)
        self.win.blit(title, (constants.WIDTH//2 - title.get_width()//2, 30))

        # Profile summary
        y_offset = 120
        for category, data in self.profile.profile.items():
            text = f"{category}: {data['name']} (+{data['score']} pts)"
            text_surface = constants.TEXT_FONT.render(text, True, constants.BLACK)
            self.win.blit(text_surface, (100, y_offset))
            y_offset += 40

        # Skills with Priority Queue
        y_offset += 20
        skills_title = constants.TEXT_FONT.render("Top Skills (Priority Queue):", True, constants.BLUE)
        self.win.blit(skills_title, (100, y_offset))
        y_offset += 35

        top_skills = self.skill_queue.get_top_skills(5)
        for skill, priority in top_skills:
            skill_text = f"  - {skill} (Priority: {priority})"
            skill_surface = constants.SMALL_FONT.render(skill_text, True, constants.DARK_GRAY)
            self.win.blit(skill_surface, (120, y_offset))
            y_offset += 30

        # Synergy score from Graph
        synergy = self.profile_graph.get_synergy_score()
        synergy_text = f"Profile Synergy Bonus: +{synergy} pts"
        synergy_surface = constants.TEXT_FONT.render(synergy_text, True, constants.GREEN)
        self.win.blit(synergy_surface, (100, y_offset + 10))

        # Final score
        final_score = self.profile.total_score + synergy
        rating, color = self.profile.get_rating()

        y_offset += 60
        final_text = f"FINAL SCORE: {final_score}"
        final_surface = constants.HEADING_FONT.render(final_text, True, color)
        self.win.blit(final_surface, (constants.WIDTH//2 - final_surface.get_width()//2, y_offset))

        rating_text = f"Rating: {rating}"
        rating_surface = constants.HEADING_FONT.render(rating_text, True, color)
        self.win.blit(rating_surface, (constants.WIDTH//2 - rating_surface.get_width()//2, y_offset + 50))

        # Restart button
        self.restart_button.draw(self.win)

    def handle_choice(self, buttons, category, next_state):
        for button in buttons:
            if button.is_clicked(pygame.mouse.get_pos()):
                choice_data = button.choice_data
                self.profile.add_choice(category, choice_data["name"], choice_data["score"])
                self.decision_tree.add_decision(category, choice_data["name"])

                # Add connections to profile graph (synergy between components)
                if len(self.profile.profile) > 1:
                    prev_category = list(self.profile.profile.keys())[-2]
                    weight = random.randint(5, 15)
                    self.profile_graph.add_connection(prev_category, category, weight)

                self.state = next_state
                return True
        return False

    def handle_skills(self):
        for button in self.skill_buttons:
            if button.is_clicked(pygame.mouse.get_pos()):
                if button.selected:
                    button.selected = False
                    self.selected_skills.remove(button.skill)
                elif len(self.selected_skills) < 5:
                    button.selected = True
                    self.selected_skills.append(button.skill)
                    self.skill_queue.add_skill(button.skill, button.priority)

        if len(self.selected_skills) == 5 and self.finish_button.is_clicked(pygame.mouse.get_pos()):
            # Calculate skills score
            skills_score = sum(priority for _, priority in self.skill_queue.get_top_skills(5))
            self.profile.add_choice("Skills", ", ".join(self.selected_skills), skills_score // 5)
            self.state = GameState.PROFILE_PICTURE

    def run(self):
        while self.running:
            self.clock.tick(constants.FPS)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                # Handle NAME_INPUT events separately (needs all event types)
                if self.state == GameState.NAME_INPUT:
                    result = self.name_input.handle_event(event)
                    if result == "continue":
                        # Store user data in profile
                        user_data = self.name_input.get_user_data()
                        self.profile.add_choice("User Info",
                                               f"{user_data['name']} - {user_data['title']}",
                                               0)  # No score for personal info
                        self.state = GameState.RESULTS

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.state == GameState.MENU:
                        if self.menu_button.is_clicked(mouse_pos):
                            self.state = GameState.PHOTO

                    elif self.state == GameState.PHOTO:
                        self.handle_choice(self.photo_buttons, "Photo", GameState.HEADLINE)

                    elif self.state == GameState.HEADLINE:
                        self.handle_choice(self.headline_buttons, "Headline", GameState.BIO)

                    elif self.state == GameState.BIO:
                        self.handle_choice(self.bio_buttons, "Bio", GameState.SKILLS)

                    elif self.state == GameState.SKILLS:
                        self.handle_skills()

                    elif self.state == GameState.PROFILE_PICTURE:
                        result = self.profile_picture_selector.handle_click(mouse_pos)
                        if result == "continue":
                            # Add profile picture choice to profile
                            pic_data = self.profile_picture_selector.get_selected_data()
                            if pic_data:
                                self.profile.add_choice("Professional Avatar", pic_data["name"], pic_data["score"])
                                self.decision_tree.add_decision("Professional Avatar", pic_data["name"])
                            self.state = GameState.NAME_INPUT

                    elif self.state == GameState.RESULTS:
                        if self.restart_button.is_clicked(mouse_pos):
                            self.__init__(self.win)

            # Update hover states
            if self.state == GameState.MENU:
                self.menu_button.update_hover(mouse_pos)
            elif self.state == GameState.PHOTO:
                for btn in self.photo_buttons:
                    btn.update_hover(mouse_pos)
            elif self.state == GameState.HEADLINE:
                for btn in self.headline_buttons:
                    btn.update_hover(mouse_pos)
            elif self.state == GameState.BIO:
                for btn in self.bio_buttons:
                    btn.update_hover(mouse_pos)
            elif self.state == GameState.SKILLS:
                for btn in self.skill_buttons:
                    btn.update_hover(mouse_pos)
                self.finish_button.update_hover(mouse_pos)
            elif self.state == GameState.PROFILE_PICTURE:
                self.profile_picture_selector.update_hover(mouse_pos)
            elif self.state == GameState.NAME_INPUT:
                dt = self.clock.get_time()
                self.name_input.update(mouse_pos, dt)
            elif self.state == GameState.RESULTS:
                self.restart_button.update_hover(mouse_pos)

            # Drawing
            if self.state == GameState.MENU:
                self.draw_menu()
            elif self.state == GameState.PHOTO:
                self.draw_choice_stage("Choose Your Profile Photo", self.photo_buttons, "Photo")
            elif self.state == GameState.HEADLINE:
                self.draw_choice_stage("Choose Your Headline", self.headline_buttons, "Headline")
            elif self.state == GameState.BIO:
                self.draw_choice_stage("Choose Your Bio/Summary", self.bio_buttons, "Bio")
            elif self.state == GameState.SKILLS:
                self.draw_skills_stage()
            elif self.state == GameState.PROFILE_PICTURE:
                self.profile_picture_selector.draw(self.win)
            elif self.state == GameState.NAME_INPUT:
                self.name_input.draw(self.win)
            elif self.state == GameState.RESULTS:
                self.draw_results()

            pygame.display.update()

        pygame.quit()
