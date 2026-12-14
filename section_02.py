from testing import Player; import random; import sys; import csv; import time

sys.dont_write_bytecode = True

file_name = "players.csv"

def play(players: list[Player]):
    for idx, p in enumerate(players):
        for j in range(idx+1, len(players)):
            battle(idx, p, players[j])

def battle(idx, p1, p2): #Needs something that isn't a list to call get_play
    #p1.get_play(idx, p1, p2)
    match_num = 1
    print(f"Match {match_num}: {p1[0]} ({match_num}) vs {p2} ({p2(match_num)}) - ")
    time.sleep(0.25)

def play_game():
    try:
        player_list = []
        with open(file_name, "r", newline = "") as file:
            reader = csv.DictReader(file)
            next(reader)
            for row in reader:
                player_info = [row["name"], [row["play1"], row["play2"], row["play3"], row["play4"], row["play5"]]]
                if not row["name"] or not row["name"].strip:
                    print(f"{row["name"]} skipped...")
                elif any(play not in ["r", "p", "s"] for play in player_info[1]):
                    print(f"{row["name"]} skipped...")
                else:
                    player_list.append(player_info)
        if len(player_list) < 2:
            print("There must be at least 2 players with valid moves in the csv file.")
            quit
    except FileNotFoundError:
        print(f"'{file_name}' not found")
    play(player_list)


if __name__ == "__main__":
    play_game()