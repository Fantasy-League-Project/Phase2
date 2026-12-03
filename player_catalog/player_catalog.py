
from player_catalog.player import Player


class PlayerCatalog:

    def __init__(self):
        # Stores Player objects using player IDs as keys
        self.players = {}

    # Add a player to the catalog
    def add_player(self, player):

        if not isinstance(player, Player):
            raise TypeError("Only Player objects can be added")

        self.players[player.player_id] = player

    # Retrieve player using ID
    def get_player(self, player_id):

        return self.players.get(player_id)

    # Retrieve all players
    def get_all_players(self):

        return list(self.players.values())

    # Display all players
    def display_players(self):

        print("\n========== PLAYER CATALOG ==========")

        for player in self.players.values():
            player.display_info()
            print("------------------------")

    # Remove player using ID
    def remove_player(self, player_id):

        return self.players.pop(player_id, None)
