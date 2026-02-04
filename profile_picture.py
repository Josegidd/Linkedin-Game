import pygame
import constants
import os


class ProfilePicture:
    """Class to handle profile picture selection with different profession avatars"""

    def __init__(self, x, y, size, profession, color, image_path=None):
        """
        Initialize a profile picture option

        Args:
            x: X position
            y: Y position
            size: Size of the square profile picture
            profession: Name of the profession
            color: Color representing the profession
            image_path: Path to the profile image file
        """
        self.rect = pygame.Rect(x, y, size, size)
        self.profession = profession
        self.base_color = color
        self.color = color
        self.size = size
        self.hover = False
        self.selected = False
        self.score = 0  # Will be set based on profession

        # Load and scale the image
        self.image = None
        self.image_surface = None
        if image_path and os.path.exists(image_path):
            try:
                self.image = pygame.image.load(image_path)
                # Scale image to fit the size
                self.image = pygame.transform.scale(self.image, (size, size))
                # Create circular mask for the image
                self.image_surface = self._create_circular_image(self.image, size)
            except Exception as e:
                print(f"Error loading image {image_path}: {e}")
                self.image = None

        # Colors for different states (used if no image)
        self.hover_color = self._lighten_color(color, 50)
        self.selected_color = self._lighten_color(color, 80)

    def _lighten_color(self, color, amount):
        """Lighten a color by a given amount"""
        return tuple(min(255, c + amount) for c in color)

    def _create_circular_image(self, image, size):
        """Create a circular version of the image"""
        # Create a surface with per-pixel alpha
        circle_surface = pygame.Surface((size, size), pygame.SRCALPHA)
        # Draw a circle mask
        pygame.draw.circle(circle_surface, (255, 255, 255, 255), (size // 2, size // 2), size // 2)
        # Create a copy of the image
        circular_img = pygame.Surface((size, size), pygame.SRCALPHA)
        circular_img.blit(image, (0, 0))
        # Apply the circular mask
        circular_img.blit(circle_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        return circular_img

    def update_hover(self, mouse_pos):
        """Update hover state based on mouse position"""
        self.hover = self.rect.collidepoint(mouse_pos)

        # Update color based on state
        if self.selected:
            self.color = self.selected_color
        elif self.hover:
            self.color = self.hover_color
        else:
            self.color = self.base_color

    def is_clicked(self, mouse_pos):
        """Check if the profile picture was clicked"""
        return self.rect.collidepoint(mouse_pos)

    def draw(self, win):
        """Draw the profile picture"""
        center = self.rect.center
        radius = self.size // 2

        # If image is loaded, draw it
        if self.image_surface:
            # Draw the circular image
            win.blit(self.image_surface, self.rect.topleft)
        else:
            # Draw the placeholder circle
            pygame.draw.circle(win, self.color, center, radius)
            # Draw profession initial in the center
            if constants.HEADING_FONT:
                initial = self.profession[0].upper()
                text = constants.HEADING_FONT.render(initial, True, constants.WHITE)
                text_rect = text.get_rect(center=center)
                win.blit(text, text_rect)

        # Draw border (on top of image or placeholder)
        border_color = constants.GOLD if self.selected else constants.DARK_GRAY
        border_width = 5 if self.selected else 2
        if self.hover and not self.selected:
            border_color = constants.BLUE
            border_width = 4
        pygame.draw.circle(win, border_color, center, radius, border_width)

        # Draw profession name below
        if constants.SMALL_FONT:
            name_text = constants.SMALL_FONT.render(self.profession, True, constants.BLACK)
            name_rect = name_text.get_rect(center=(center[0], self.rect.bottom + 20))
            win.blit(name_text, name_rect)

        # Draw score on hover
        if self.hover and constants.SMALL_FONT:
            score_text = f"+{self.score} pts"
            score_surf = constants.SMALL_FONT.render(score_text, True, constants.GREEN)
            score_rect = score_surf.get_rect(center=(center[0], self.rect.bottom + 40))
            win.blit(score_surf, score_rect)


class ProfilePictureSelector:
    """Main class to manage profile picture selection stage"""

    # Profession data with colors, scores, and image paths
    PROFESSIONS = [
        {"name": "Engineer", "color": (70, 130, 180), "score": 100, "image": "images/engineer.jpg"},
        {"name": "Designer", "color": (255, 105, 180), "score": 90, "image": "images/designer.jpg"},
        {"name": "Developer", "color": (34, 139, 34), "score": 100, "image": "images/developer.jpg"},
        {"name": "Manager", "color": (184, 134, 11), "score": 85, "image": "images/manager.jpg"},
        {"name": "Teacher", "color": (138, 43, 226), "score": 80, "image": "images/teacher (1).jpg"},
        {"name": "Artist", "color": (220, 20, 60), "score": 75, "image": "images/artist.png"},
        {"name": "Scientist", "color": (0, 191, 255), "score": 95, "image": "images/scientist.png"},
        {"name": "Writer", "color": (210, 105, 30), "score": 85, "image": "images/writer.png"},
    ]

    def __init__(self):
        """Initialize the profile picture selector"""
        self.selected_picture = None
        self.score_checked = False
        self.profile_pictures = []
        self._create_profile_pictures()

        # Create buttons
        from button import Button
        self.check_score_button = Button(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT - 150,
            200, 50,
            "Check Score",
            constants.BLUE
        )

        self.continue_button = Button(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT - 80,
            200, 50,
            "Continue",
            constants.GREEN
        )
        self.continue_button.disabled = True

    def _create_profile_pictures(self):
        """Create profile picture options in a grid layout"""
        size = 100
        cols = 4
        start_x = 150
        start_y = 180
        spacing_x = 200
        spacing_y = 180

        for i, prof_data in enumerate(self.PROFESSIONS):
            row = i // cols
            col = i % cols
            x = start_x + col * spacing_x
            y = start_y + row * spacing_y

            picture = ProfilePicture(
                x, y, size,
                prof_data["name"],
                prof_data["color"],
                prof_data.get("image")  # Pass image path
            )
            picture.score = prof_data["score"]
            self.profile_pictures.append(picture)

    def handle_click(self, mouse_pos):
        """Handle mouse click events"""
        # Check profile picture clicks
        for picture in self.profile_pictures:
            if picture.is_clicked(mouse_pos):
                # Deselect all others
                for p in self.profile_pictures:
                    p.selected = False
                # Select this one
                picture.selected = True
                self.selected_picture = picture
                self.score_checked = False
                self.continue_button.disabled = True
                return True

        # Check score button click
        if self.selected_picture and self.check_score_button.is_clicked(mouse_pos):
            self.score_checked = True
            self.continue_button.disabled = False
            return True

        # Check continue button click
        if self.score_checked and not self.continue_button.disabled:
            if self.continue_button.is_clicked(mouse_pos):
                return "continue"

        return False

    def update_hover(self, mouse_pos):
        """Update hover states for all elements"""
        for picture in self.profile_pictures:
            picture.update_hover(mouse_pos)

        self.check_score_button.update_hover(mouse_pos)
        if not self.continue_button.disabled:
            self.continue_button.update_hover(mouse_pos)

    def draw(self, win):
        """Draw the profile picture selection stage"""
        win.fill(constants.WHITE)

        # Title
        if constants.HEADING_FONT:
            title = constants.HEADING_FONT.render(
                "Choose Your Professional Avatar",
                True,
                constants.BLUE
            )
            win.blit(title, (constants.WIDTH // 2 - title.get_width() // 2, 30))

        # Instructions
        if constants.TEXT_FONT:
            instruction = "Select the profession that best represents you:"
            instr_surf = constants.TEXT_FONT.render(instruction, True, constants.BLACK)
            win.blit(instr_surf, (constants.WIDTH // 2 - instr_surf.get_width() // 2, 90))

        # Draw all profile pictures
        for picture in self.profile_pictures:
            picture.draw(win)

        # Draw selected profession info
        if self.selected_picture and constants.TEXT_FONT:
            info_text = f"Selected: {self.selected_picture.profession}"
            info_surf = constants.TEXT_FONT.render(info_text, True, constants.BLUE)
            win.blit(info_surf, (constants.WIDTH // 2 - info_surf.get_width() // 2, 550))

        # Draw score if checked
        if self.score_checked and self.selected_picture and constants.HEADING_FONT:
            score_text = f"Score: +{self.selected_picture.score} points!"
            score_surf = constants.HEADING_FONT.render(score_text, True, constants.GREEN)
            win.blit(score_surf, (constants.WIDTH // 2 - score_surf.get_width() // 2, 580))

        # Draw buttons
        self.check_score_button.draw(win)
        if not self.continue_button.disabled:
            self.continue_button.draw(win)
        else:
            # Draw disabled continue button
            disabled_button = self.continue_button
            pygame.draw.rect(win, constants.GRAY, disabled_button.rect, border_radius=5)
            if constants.TEXT_FONT:
                text = constants.TEXT_FONT.render(disabled_button.text, True, constants.DARK_GRAY)
                text_rect = text.get_rect(center=disabled_button.rect.center)
                win.blit(text, text_rect)

    def get_selected_data(self):
        """Get the selected profile picture data"""
        if self.selected_picture:
            return {
                "name": self.selected_picture.profession,
                "score": self.selected_picture.score
            }
        return None

    def reset(self):
        """Reset the selector state"""
        self.selected_picture = None
        self.score_checked = False
        self.continue_button.disabled = True
        for picture in self.profile_pictures:
            picture.selected = False
