# ==========================================================
# CRICKET FANTASY POINTS CALCULATION SYSTEM
# ==========================================================

# Store round-wise player statistics and points

ROUND_STATS = {}
ROUND_POINTS = {}


# ----------------------------------------------------------
# 1. FANTASY POINTS RULES
# ----------------------------------------------------------

POINTS = {
    "run": 1,
    "four": 1,
    "six": 2,
    "wicket": 25,
    "catch": 8,
    "stumping": 12,
    "run_out": 12,
    "fifty": 10,
    "hundred": 20,
    "duck": -5
}


# ----------------------------------------------------------
# 2. CALCULATE PLAYER POINTS
# ----------------------------------------------------------

def calculate_points(stats):

    points = 0

    points += stats["runs"] * POINTS["run"]
    points += stats["fours"] * POINTS["four"]
    points += stats["sixes"] * POINTS["six"]
    points += stats["wickets"] * POINTS["wicket"]
    points += stats["catches"] * POINTS["catch"]
    points += stats["stumpings"] * POINTS["stumping"]
    points += stats["run_outs"] * POINTS["run_out"]

    # Bonus for half-century
    if stats["runs"] >= 50 and stats["runs"] < 100:
        points += POINTS["fifty"]

    # Bonus for century
    elif stats["runs"] >= 100:
        points += POINTS["hundred"]

    # Duck penalty
    if stats["runs"] == 0 and stats["played"]:
        points += POINTS["duck"]

    return points


# ----------------------------------------------------------
# 3. GET VALID INTEGER INPUT
# ----------------------------------------------------------

def get_integer(message):

    while True:

        try:
            value = int(input(message))

            if value < 0:
                print("Please enter a positive number.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a whole number.")


# ----------------------------------------------------------
# 4. ENTER PLAYER STATISTICS
# ----------------------------------------------------------

def get_player_stats():

    print("\nEnter Player Statistics")

    stats = {}

    stats["runs"] = get_integer("Runs scored: ")
    stats["fours"] = get_integer("Number of fours: ")
    stats["sixes"] = get_integer("Number of sixes: ")
    stats["wickets"] = get_integer("Wickets taken: ")
    stats["catches"] = get_integer("Catches: ")
    stats["stumpings"] = get_integer("Stumpings: ")
    stats["run_outs"] = get_integer("Run outs: ")

    stats["played"] = True

    return stats


# ----------------------------------------------------------
# 5. ADD ROUND
# ----------------------------------------------------------

def add_round():

    round_name = input("\nEnter Round Name: ").strip()

    if not round_name:
        print("Round name cannot be empty.")
        return

    if round_name in ROUND_POINTS:
        print("This round already exists!")
        return

    number_of_players = get_integer(
        "Enter number of players: "
    )

    if number_of_players == 0:
        print("At least one player is required.")
        return

    ROUND_STATS[round_name] = {}
    ROUND_POINTS[round_name] = {}

    for i in range(number_of_players):

        print(f"\n========== PLAYER {i + 1} ==========")

        player_id = input("Enter Player ID: ").strip()

        if not player_id:
            print("Player ID cannot be empty. Try again.")
            continue

        if player_id in ROUND_STATS[round_name]:
            print("Player ID already exists in this round!")
            continue

        stats = get_player_stats()

        points = calculate_points(stats)

        ROUND_STATS[round_name][player_id] = stats
        ROUND_POINTS[round_name][player_id] = points

        print("\nPlayer Points:", points)

    if not ROUND_POINTS[round_name]:
        del ROUND_STATS[round_name]
        del ROUND_POINTS[round_name]
        print("No valid players were added.")
        return

    print("\nRound added successfully!")


# ----------------------------------------------------------
# 6. DISPLAY ROUND POINTS
# ----------------------------------------------------------

def display_round_points():

    if not ROUND_POINTS:
        print("\nNo round data available.")
        return

    for round_name, players in ROUND_POINTS.items():

        print(f"\n========== {round_name} ==========")

        for player_id, points in players.items():

            print(
                f"Player ID: {player_id} | "
                f"Points: {points}"
            )


# ----------------------------------------------------------
# 7. DISPLAY PLAYER TOTAL POINTS
# ----------------------------------------------------------

def calculate_player_totals():

    player_totals = {}

    for round_points in ROUND_POINTS.values():

        for player_id, points in round_points.items():

            player_totals[player_id] = (
                player_totals.get(player_id, 0) + points
            )

    return player_totals


def display_leaderboard():

    player_totals = calculate_player_totals()

    if not player_totals:
        print("\nNo player data available.")
        return

    print("\n========== LEADERBOARD ==========")

    sorted_players = sorted(
        player_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for rank, (player_id, points) in enumerate(
        sorted_players, start=1
    ):

        print(
            f"{rank}. Player ID: {player_id} | "
            f"Total Points: {points}"
        )


# ----------------------------------------------------------
# 8. DISPLAY WINNER
# ----------------------------------------------------------

def display_winner():

    player_totals = calculate_player_totals()

    if not player_totals:
        print("\nNo player data available.")
        return

    highest_points = max(player_totals.values())

    winners = [
        player_id
        for player_id, points in player_totals.items()
        if points == highest_points
    ]

    print("\n========== FINAL WINNER ==========")

    if len(winners) == 1:

        print("Winner Player ID:", winners[0])
        print("Total Fantasy Points:", highest_points)
        print("CONGRATULATIONS!")

    else:

        print("IT'S A TIE!")

        print("Winner Player IDs:", ", ".join(winners))

        print("Total Fantasy Points:", highest_points)

    print("==================================")


# ----------------------------------------------------------
# 9. DISPLAY MENU
# ----------------------------------------------------------

def display_menu():

    print("\n")
    print("==========================================")
    print("       CRICKET FANTASY POINTS SYSTEM")
    print("==========================================")

    print("1. Add New Round")
    print("2. Display Round Points")
    print("3. Display Leaderboard")
    print("4. Display Final Winner")
    print("5. Exit")

    print("==========================================")


# ----------------------------------------------------------
# 10. MAIN PROGRAM
# ----------------------------------------------------------

def main():

    while True:

        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":

            add_round()

        elif choice == "2":

            display_round_points()

        elif choice == "3":

            display_leaderboard()

        elif choice == "4":

            display_winner()

        elif choice == "5":

            print("\nThank you for using Cricket Fantasy System!")
            print("Program closed successfully.")
            break

        else:

            print("\nInvalid choice! Please select 1 to 5.")


# ----------------------------------------------------------
# 11. START PROGRAM
# ----------------------------------------------------------

if __name__ == "__main__":

    main()