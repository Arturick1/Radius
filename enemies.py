import pygame
from pygame.sprite import Sprite
from random import randint

class Enemy(Sprite):
    """A class to represent a single enemy."""

    def __init__(self, rg):
        super().__init__()
        self.screen = rg.screen

        # Load the enemy and set its rect attribute.
        self.image = pygame.image.load('images/enemy_temp.bmp')
        self.rect = self.image.get_rect()
        self.settings = rg.settings

        # Start the enemy on the right side of the screen in a random position.

        self.entrance = randint(100, 700)
        self.rect.x = 1250
        self.rect.y = self.entrance

        # Store the enemy's current location.

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        self.x -= self.settings.enemy_speed
        self.rect.x = self.x