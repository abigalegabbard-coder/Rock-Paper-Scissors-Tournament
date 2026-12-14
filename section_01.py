import csv; import random; import time

class InvalidResultError(Exception):
    pass

class Player():
    def __init__(self, name, plays):
        """Initalizes the name, plays, and statistics"""
        self.name = name
        self.plays = plays

        #These are in the __init__ function because they are for each player...?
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
                player_info = [row["name"], row[f"play{round_number+1}"]]
                content.append(player_info)
        return content

    def record_round(self, result): #Updates the round variables
        """Increment the appropriate round statistic"""
        result = result.strip().lower()
        if result == "win":
            self.round_wins += 1
        elif result == "tie":
            self.round_ties += 1
        elif result == "loss":
            self.round_losses += 1
        else:
            raise InvalidResultError("Must pass in 'win', 'loss', or 'tie'.")

    def record_series(self, result): #Updates the series statistics
        """Increment the appropriate series statistic"""
        result = result.strip().lower()
        if result == "win":
            self.series_wins += 1
        elif result == "tie":
            self.series_ties += 1
        elif result == "loss":
            self.series_losses += 1
        else:
            raise InvalidResultError("Must pass in 'win', 'loss', or 'tie'.")

    def __str__(self):
        """Returns a readable representation of the player and statistics"""
        # Number 8 on the assignment sheet


if __name__ == "__main__":
    player = Player("name", [])
    info = player.get_play(0)
    print(info)