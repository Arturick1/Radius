import pygame

class Fighter:
    """A class to manage the player's fighter ship."""

    def __init__(self, rg):
        """Initialize fighter assets"""
        self.screen = rg.screen
        self.screen_rect = rg.screen.get_rect()
        self.settings = rg.settings

        # Load fighter image and get its rect.
        self.image = pygame.image.load('images/fighter_temp.bmp')
        self.rect = self.image.get_rect()

        # Position new fighters in the center left of the screen.
        self.rect.midleft = self.screen_rect.midleft
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        # Default fighter to not be moving.
        self.moving_up = False
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Update fighter's position based on movement flags."""
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.fighter_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.fighter_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.fighter_speed
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.fighter_speed

        self.rect.x = self.x
        self.rect.y = self.y
