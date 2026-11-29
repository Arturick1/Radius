import sys

import pygame
from settings import Settings
from fighter import Fighter
from bullet import Bullet
from enemies import Enemy

class Radius_Game:
    """Overall class to manage Radius."""
    def __init__(self):
        """Initialize the game."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Radius")

        self.fighter = Fighter(self)
        self.bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        self._spawn_enemy()

    def run_game(self):
        while True:
            self._check_events()
            self._update_screen()
            self.fighter.update()
            self._update_bullets()
            self._spawn_enemy()
            self._update_enemies()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._keyup_events(event)

    def _keydown_events(self, event):
        """Events when keys are pressed."""
        if event.key == pygame.K_UP:
            self.fighter.moving_up = True
        if event.key == pygame.K_DOWN:
            self.fighter.moving_down = True
        if event.key == pygame.K_LEFT:
            self.fighter.moving_left = True
        if event.key == pygame.K_RIGHT:
            self.fighter.moving_right = True
        if event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _keyup_events(self, event):
        """Events when keys are released."""
        if event.key == pygame.K_UP:
            self.fighter.moving_up = False
        if event.key == pygame.K_DOWN:
            self.fighter.moving_down = False
        if event.key == pygame.K_LEFT:
            self.fighter.moving_left = False
        if event.key == pygame.K_RIGHT:
            self.fighter.moving_right = False    

    def _fire_bullet(self):
        """Create a new bullet and add it to bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.left > 1200:
                self.bullets.remove(bullet)
        self._check_bullet_enemy_collisions()

    def _update_screen(self):
        """Update images on the screen and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.fighter.blitme()
        self.enemies.draw(self.screen)
        pygame.display.flip()

    def _spawn_enemy(self):
        enemy = Enemy(self)
        if len(self.enemies) == 0:
            self.enemies.add(enemy)
            self.last_enemy = enemy
        else:
            if self.last_enemy.rect.right < 1100:
                self.enemies.add(enemy)
                self.last_enemy = enemy

    def _update_enemies(self):
        self.enemies.update()
        for enemy in self.enemies.copy():
            if enemy.rect.right < 0:
                self.enemies.remove(enemy)

    def _check_bullet_enemy_collisions(self):
        pygame.sprite.groupcollide(self.bullets, self.enemies, True, True)

if __name__ == '__main__':
    # Make a game instance, and run the game.
    rg = Radius_Game()
    rg.run_game()