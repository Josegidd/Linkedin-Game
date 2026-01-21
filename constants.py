import pygame

# Initialize fonts (will be called after pygame.init() in main)
def init_fonts():
    global TITLE_FONT, HEADING_FONT, TEXT_FONT, SMALL_FONT
    TITLE_FONT = pygame.font.Font(None, 48)
    HEADING_FONT = pygame.font.Font(None, 36)
    TEXT_FONT = pygame.font.Font(None, 24)
    SMALL_FONT = pygame.font.Font(None, 20)

# Window constants
WIDTH, HEIGHT = 1000, 700
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 119, 181)  # LinkedIn Blue
LIGHT_BLUE = (135, 206, 250)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
GOLD = (255, 215, 0)

# Font placeholders (initialized by init_fonts)
TITLE_FONT = None
HEADING_FONT = None
TEXT_FONT = None
SMALL_FONT = None

# Game data
PHOTO_CHOICES = [
    {"name": "Professional Headshot", "score": 100, "desc": "Clear, professional photo", "color": GREEN},
    {"name": "Casual Selfie", "score": 40, "desc": "Too informal", "color": RED},
    {"name": "Group Photo", "score": 50, "desc": "Hard to identify you", "color": RED},
    {"name": "Business Attire", "score": 90, "desc": "Professional look", "color": LIGHT_BLUE},
]

HEADLINE_CHOICES = [
    {"name": "Student at University", "score": 50, "desc": "Basic, no differentiation", "color": GOLD},
    {"name": "Aspiring Data Scientist | Python Enthusiast", "score": 95, "desc": "Specific & engaging", "color": GREEN},
    {"name": "Looking for Opportunities", "score": 30, "desc": "Too vague", "color": RED},
    {"name": "CS Student | AI/ML | Problem Solver", "score": 100, "desc": "Excellent: skills + passion", "color": GREEN},
]

BIO_CHOICES = [
    {"name": "Short & Generic", "score": 40, "desc": "Lacks detail", "color": RED},
    {"name": "Detailed with Projects", "score": 100, "desc": "Shows achievements", "color": GREEN},
    {"name": "Copy-Pasted Template", "score": 25, "desc": "Not authentic", "color": RED},
    {"name": "Story-Driven with Skills", "score": 95, "desc": "Engaging & professional", "color": LIGHT_BLUE},
]

AVAILABLE_SKILLS = [
    ("Python", 100),
    ("Data Structures", 95),
    ("Machine Learning", 90),
    ("Communication", 85),
    ("Teamwork", 80),
    ("JavaScript", 75),
    ("Photography", 30),
    ("Gaming", 20),
    ("Social Media", 40),
    ("Problem Solving", 95),
]
