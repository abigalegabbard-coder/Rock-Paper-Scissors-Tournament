from class_file import Player; import sys; import csv; import time

sys.dont_write_bytecode = True

file_name = "players.csv"

def play(players: list[Player]):
    for idx, p in enumerate(players):
        for j in range(idx+1, len(players)):
            battle(p, players[j])

def battle(p1, p2):
    series_num = 1
    print(p1.get_play(series_num, p2.name))
    match_num = 1
    while True:
        decide_round_winner(p1, p2, match_num)
        if match_num < 5:
            match_num += 1
        elif match_num >= 6:
            break
    series_decision = decide_series_winner(p1, p2)
    print(f"SERIES RESULT: {p1.name} {series_decision} {p2.name} ({p1.round_wins}-{p1.round_losses}-{p1.round_ties})")

def decide_series_winner(p1, p2):
    if p1.round_wins >= 3:
        p1.record_series("win"); p2.record_series("loss")
        return "beats"
    elif p1.round_losses >= 3:
        p1.record_series("loss"); p2.record_series("win")
        return "loses"
    elif p1.round_wins == 2 and p1.round_losses == 2 or p1.round_ties >= 3:
        p1.record_series("tie"); p2.record_series("tie")
        return "ties"

def decide_round_winner(p1, p2, match_num):
    name1 = p1.name; name2 = p2.name
    move1 = p1.plays[match_num - 1].lower(); move2 = p2.plays[match_num - 1].lower()
    if (move1 == "r" and move2 == "s") or (move1 == "s" and move2 == "p") or (move1 == "p" and move2 == "r"):
        p1.record_round("win"); p2.record_round("loss")
        print(f"{name1} beat {name2}")
        return name1
    elif (move2 == "r" and move1 == "s") or (move2 == "s" and move1 == "p") or (move2 == "p" and move1 == "r"):
        p1.record_round("loss"); p2.record_round("win")
        return name2
    else:
        p1.record_round("tie"); p2.record_round("tie")
        return "tie"
    
def play_game():
    try:
        player_list = []
        invalid_rows = 0
        with open(file_name, "r", newline = "") as file:
            reader = csv.DictReader(file)
            for row in reader:
                plays = [row["play1"], row["play2"], row["play3"], row["play4"], row["play5"]]
                player_info = Player(
                    row["name"], 
                    plays
                    )
                if row["name"].strip() == "" or not all(move in {"r", "p", "s", "R", "P", "S"} for move in plays):
                    invalid_rows += 1
                else:
                    player_list.append(player_info)
        if len(player_list) < 2:
            print("There must be at least 2 players with valid moves in the csv file.")
            return
        print(f"{invalid_rows} invalid player(s) skipped...") #works!
    except FileNotFoundError:
        print(f"'{file_name}' not found")
    play(player_list)


if __name__ == "__main__":
    play_game()