import csv; import random; import time

class InvalidResultError(Exception):
    pass

class Player():
    def __init__(self, name, plays):
        """Initalizes the name, plays, and statistics"""
        self.name = name
        self.plays = plays

        self.series_wins = 0
        self.series_losses = 0
        self.series_ties = 0

        self.round_wins = 0
        self.round_losses = 0
        self.round_ties = 0

    def get_play(self, round_number):
        """Returns the play for match 1 through 5 (one based)"""
        content = []
        with open("players.csv", "r", newline = "", encoding = "utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                player_info = [row["name"], row[f"play{round_number}"]]
                content.append(player_info)
        return content

    def record_round(self, result): #Updates the round variables
        """Increment the appropriate round statistic"""
        pass

    def record_series(self, result): #Updates the series statistics
        """Increment the appropriate series statistic"""
        pass

    def __str__(self): #Basically a print results...???
        """Returns a readable representation of the player and statistics"""
        pass


if __name__ == "__main__":
    player = Player("name", [])
    info = player.get_play(1)
    print(info)