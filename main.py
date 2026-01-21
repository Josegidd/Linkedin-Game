import pygame
from constants import WIDTH, HEIGHT, init_fonts
from linkedin_game import LinkedInGame

# Initialize Pygame
pygame.init()

# Initialize fonts after pygame.init()
init_fonts()

# Create window
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("LinkedIn Profile Builder Game")

# Main
if __name__ == "__main__":
    game = LinkedInGame(WIN)
    game.run()
