
from player_catalog.player import Player
from player_catalog.scoring_rules import ScoringRule
from player_catalog.player_catalog import PlayerCatalog


print("\n========== PLAYER CATALOG TEST ==========")

catalog = PlayerCatalog()

# Create player objects
player1 = Player(
    "P001", "Virat Kohli", "India", "RCB",
    "Batsman", "Right Hand", "None", "Active"
)

player2 = Player(
    "P002", "Rohit Sharma", "India", "MI",
    "Batsman", "Right Hand", "None", "Active"
)

player3 = Player(
    "P003", "Jasprit Bumrah", "India", "MI",
    "Bowler", "Right Hand", "Right Arm Fast", "Active"
)

# Add players
catalog.add_player(player1)
catalog.add_player(player2)
catalog.add_player(player3)

# Display all players
catalog.display_players()

# Retrieve specific player
print("\nSearching for P002:")

player = catalog.get_player("P002")

if player:
    player.display_info()
else:
    print("Player not found")

# Get all players
print("\nTotal Players:", len(catalog.get_all_players()))

# Remove player
catalog.remove_player("P003")

print("\nAfter removing P003:")
print("Total Players:", len(catalog.get_all_players()))
from player_catalog.sample_players import sample_players
from player_catalog.player_catalog import PlayerCatalog

catalog = PlayerCatalog()

for player in sample_players:
    catalog.add_player(player)

catalog.display_players()

print("Total players:", len(catalog.get_all_players()))


from player_catalog.sample_scoring import scoring

print("\n========== SCORING RULE TESTING ==========")

# 1. Display all rules
scoring.display_rules()

# 2. Retrieve a rule
print("\nWicket points:", scoring.get_rule("wicket"))

# 3. Update a rule
scoring.update_rule("wicket", 30)
print("Updated wicket points:", scoring.get_rule("wicket"))

# 4. Retrieve all rules
print("\nAll rules:", scoring.get_all_rules())


# 6. Test nonexistent rule
print("\nUnknown rule:", scoring.get_rule("unknown"))
