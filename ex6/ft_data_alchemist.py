import random


players = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam"
    ]
list_players: list[str] = [lp.capitalize() for lp in players]
capa_players: list[str] = [cp for cp in players if cp == cp.capitalize()]
scores: list[str, int] = {n: random.randint(80, 999) for n in list_players}
total_score = sum(scores.values())
average = round(total_score / len(list_players), 2)
high_score = {k: scores[k] for k in scores if scores[k] > average}


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print()
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {list_players}")
    print(f"New list of capitalized names only: {capa_players}")
    print(f"Score dict: {scores}")
    print(f"Score average is {average}")
    print(f"High scores: {high_score}")
