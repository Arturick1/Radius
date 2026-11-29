class Settings:
    """A class to hold all settings for Radius."""

    def __init__(self):
        # Screen settings.
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (0, 0, 0)

        # Fighter settings.
        self.fighter_speed = 2.5

        # Player bullet settings.

        self.pbullet_speed = 4.0
        self.pbullet_width = 20
        self.pbullet_height = 3
        self.pbullet_color = (255, 0, 0)
        self.bullets_allowed = 6

        # Enemy bullet settings.

        self.ebullet_speed = 2.0
        self.ebullet_width = 7
        self.ebullet_height = 7
        self.ebullet_color = (0, 255, 0)

        # Enemy unit settings.

        self.enemy_speed = 1.5
        