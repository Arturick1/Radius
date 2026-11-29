import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets."""

    def __init__(self, rg):
        """Create the bullet object."""
        super().__init__()
        self.screen = rg.screen
        self.settings = rg.settings
        self.color = self.settings.pbullet_color
        self.rect = pygame.Rect(0, 0, self.settings.pbullet_width, self.settings.pbullet_height)
        self.rect.midright = rg.fighter.rect.midright


        self.x = float(self.rect.x)

    def update(self):
        """Move the bullet."""
        # Update the exact position of the bullet.
        self.x += self.settings.pbullet_speed
        # Update the rect position.
        self.rect.x = self.x

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)
