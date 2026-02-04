import pygame
import constants


class InputField:
    """Individual text input field"""

    def __init__(self, x, y, width, height, label, placeholder=""):
        """
        Initialize an input field

        Args:
            x: X position
            y: Y position
            width: Width of the input box
            height: Height of the input box
            label: Label text for the field
            placeholder: Placeholder text
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.label = label
        self.placeholder = placeholder
        self.text = ""
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0

    def handle_event(self, event):
        """Handle keyboard input events"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN or event.key == pygame.K_TAB:
                self.active = False
            elif len(self.text) < 40:  # Max character limit
                self.text += event.unicode
            return True
        return False

    def update(self, dt):
        """Update cursor blinking"""
        self.cursor_timer += dt
        if self.cursor_timer >= 500:  # Blink every 500ms
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0

    def draw(self, win):
        """Draw the input field"""
        # Draw label
        if constants.TEXT_FONT:
            label_surf = constants.TEXT_FONT.render(self.label, True, constants.BLACK)
            win.blit(label_surf, (self.rect.x, self.rect.y - 30))

        # Draw input box
        border_color = constants.BLUE if self.active else constants.DARK_GRAY
        border_width = 3 if self.active else 2
        pygame.draw.rect(win, constants.WHITE, self.rect)
        pygame.draw.rect(win, border_color, self.rect, border_width, border_radius=5)

        # Draw text or placeholder
        if constants.TEXT_FONT:
            if self.text:
                text_surf = constants.TEXT_FONT.render(self.text, True, constants.BLACK)
            else:
                text_surf = constants.SMALL_FONT.render(self.placeholder, True, constants.GRAY)

            # Draw text with padding
            text_rect = text_surf.get_rect(midleft=(self.rect.x + 10, self.rect.centery))
            win.blit(text_surf, text_rect)

            # Draw cursor if active
            if self.active and self.cursor_visible:
                if self.text:
                    cursor_x = text_rect.right + 2
                else:
                    cursor_x = self.rect.x + 10
                cursor_y = self.rect.centery - 10
                pygame.draw.line(win, constants.BLACK,
                               (cursor_x, cursor_y),
                               (cursor_x, cursor_y + 20), 2)

    def is_filled(self):
        """Check if the field has text"""
        return len(self.text.strip()) > 0


class NameInput:
    """Class to handle user information input after profile picture selection"""

    def __init__(self):
        """Initialize the name input stage"""
        # Calculate center positions
        center_x = constants.WIDTH // 2
        field_width = 500
        field_height = 50
        start_y = 180

        # Create input fields
        self.fields = {
            "name": InputField(
                center_x - field_width // 2, start_y,
                field_width, field_height,
                "Full Name *",
                "Enter your full name"
            ),
            "title": InputField(
                center_x - field_width // 2, start_y + 100,
                field_width, field_height,
                "Professional Title *",
                "e.g., Software Engineer, Designer"
            ),
            "email": InputField(
                center_x - field_width // 2, start_y + 200,
                field_width, field_height,
                "Email Address *",
                "your.email@example.com"
            ),
            "location": InputField(
                center_x - field_width // 2, start_y + 300,
                field_width, field_height,
                "Location *",
                "City, Country"
            )
        }

        # Create continue button
        from button import Button
        self.continue_button = Button(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT - 100,
            200, 50,
            "Continue",
            constants.GREEN
        )

    def handle_event(self, event):
        """Handle input events"""
        # Handle field input
        for field in self.fields.values():
            field.handle_event(event)

        # Handle continue button click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.all_fields_filled() and self.continue_button.is_clicked(event.pos):
                return "continue"

        return False

    def update(self, mouse_pos, dt):
        """Update all fields and buttons"""
        for field in self.fields.values():
            field.update(dt)

        if self.all_fields_filled():
            self.continue_button.update_hover(mouse_pos)

    def all_fields_filled(self):
        """Check if all required fields are filled"""
        return all(field.is_filled() for field in self.fields.values())

    def draw(self, win):
        """Draw the name input stage"""
        win.fill(constants.WHITE)

        # Title
        if constants.HEADING_FONT:
            title = constants.HEADING_FONT.render(
                "Complete Your Profile",
                True,
                constants.BLUE
            )
            win.blit(title, (constants.WIDTH // 2 - title.get_width() // 2, 30))

        # Instructions
        if constants.TEXT_FONT:
            instruction = "Please enter your information below (* required)"
            instr_surf = constants.SMALL_FONT.render(instruction, True, constants.DARK_GRAY)
            win.blit(instr_surf, (constants.WIDTH // 2 - instr_surf.get_width() // 2, 90))

        # Draw all input fields
        for field in self.fields.values():
            field.draw(win)

        # Draw continue button (only if all fields filled)
        if self.all_fields_filled():
            self.continue_button.draw(win)
        else:
            # Draw disabled continue button
            disabled_button = self.continue_button
            pygame.draw.rect(win, constants.GRAY, disabled_button.rect, border_radius=5)
            if constants.TEXT_FONT:
                text = constants.TEXT_FONT.render(disabled_button.text, True, constants.DARK_GRAY)
                text_rect = text.get_rect(center=disabled_button.rect.center)
                win.blit(text, text_rect)

    def get_user_data(self):
        """Get all user input data"""
        return {
            "name": self.fields["name"].text.strip(),
            "title": self.fields["title"].text.strip(),
            "email": self.fields["email"].text.strip(),
            "location": self.fields["location"].text.strip()
        }

    def reset(self):
        """Reset all fields"""
        for field in self.fields.values():
            field.text = ""
            field.active = False
