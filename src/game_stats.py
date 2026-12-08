from pathlib import Path


class GameStats():

    """Track statistics for Alien Invasion."""
    def __init__(self, ai_settings):
        """Initialize statistics."""
        #
        self.hs_path = Path(__file__).resolve().parent.parent / "files" / "high_score.txt"
        self.ai_settings = ai_settings
        self.reset_stats()
        # Start Alien Invasion in an active state.
        self.game_active = False
        # High score should never be reset.
        self.high_score = 0
        self.level = 1
        self.get_high_score()

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.ai_settings.ship_limit
        self.score = 0

    def get_high_score(self):
        """Read high score"""
        try:
            with open(self.hs_path, 'r') as file_obj:
                self.high_score = int(file_obj.read().strip())

        except FileNotFoundError:

            with open(self.hs_path, 'w') as file_obj:
                file_obj.write(str(self.high_score))

    def set_high_score(self):
        """Write high score"""
        with open(self.hs_path, 'w') as file_obj:
            file_obj.write(str(self.high_score))
