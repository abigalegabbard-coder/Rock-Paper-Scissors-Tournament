from class_file import Player; import random; import sys; import csv; import time

sys.dont_write_bytecode = True

file_name = "players.csv"

def play(players: list[Player]):
    for idx, p in enumerate(players):
        for j in range(idx+1, len(players)):
            battle(idx, p, players[j])

def battle(idx, p1, p2):
    match_num = 1
    print(p1.get_play(idx + 1, p1, p2))
    winner = decide_winner(p1, p2, match_num)
    print(f"Match {match_num}: {p1[0]} ({match_num}) vs {p2} ({p2(match_num)}) - {winner}")
    time.sleep(0.25)

def decide_winner(p1, p2, match_num):
    name1 = p1[0]; name2 = p2[0]
    if p1[match_num] == "r" and p2[match_num] == "s" or p1[match_num] == "s" and p2[match_num] == "p" or p1[match_num] == "p" and p2[match_num] == "r":
        name1.record_round("win")
        name2.record_round("loss")
        return name1
    elif p2[match_num] == "r" and p1[match_num] == "s" or p2[match_num] == "s" and p1[match_num] == "p" or p2[match_num] == "p" and p1[match_num] == "r":
        name1.record_round("loss")
        name2.record_round("win")
        return name2
    else:
        name1.record_round("tie")
        name2.record_round("tie")
        return "tie"
    
def play_game():
    try:
        player_list = []
        invalid_rows = 0
        with open(file_name, "r", newline = "") as file:
            reader = csv.DictReader(file)
            next(reader)
            for row in reader:
                plays = [row["play1"], row["play2"], row["play3"], row["play4"], row["play5"]]
                player_info = Player(
                    row["name"], 
                    plays
                    )
                if row["name"].strip() == "" or not all(move in {"r", "p", "s"} for move in plays):
                    invalid_rows += 1
                else:
                    player_list.append(player_info)
        print(f"{invalid_rows} invalid players skipped...")
        if len(player_list) < 2:
            print("There must be at least 2 players with valid moves in the csv file.")
            quit
    except FileNotFoundError:
        print(f"'{file_name}' not found")
    play(player_list)


if __name__ == "__main__":
    play_game()