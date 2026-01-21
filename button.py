import pygame
import constants


class Button:
    """Button UI component for the game"""

    def __init__(self, x, y, width, height, text, color, text_color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color if text_color else constants.WHITE
        self.hover = False

    def draw(self, surface):
        color = self.color if not self.hover else tuple(min(c + 30, 255) for c in self.color)
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, constants.BLACK, self.rect, 2, border_radius=10)

        text_surface = constants.TEXT_FONT.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

    def update_hover(self, pos):
        self.hover = self.rect.collidepoint(pos)
