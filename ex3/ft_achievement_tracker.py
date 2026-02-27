def achievement_tracker(players: dict) -> None:
    print("=== Achievement Tracker System ===")
    all_achievements = set()
    common_achievements = None
    all_rare = set()
    for player in players:
        print(f"Player {player} achievements:{players[player]}")
        all_achievements = all_achievements.union(players[player])
        if common_achievements is None:
            common_achievements = set(players[player])
        else:
            common_achievements = \
                common_achievements.intersection(players[player])

        other_players = set()
        for p in players:
            if p != player:
                other_players = other_players.union(players[p])
        rare_achievments = players[player].difference(other_players)
        all_rare = all_rare.union(rare_achievments)

    print("\n=== Achievement Analytics ===")
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")
    print(f"Common to all players: {common_achievements}")
    print(f"Rare achievements (1 player): {all_rare}")


if __name__ == "__main__":
    players = {
        "alice": {"first_kill", "level_10", "treasure_hunter", "speed_demon"},
        "bob": {"first_kill", "level_10", "boss_slayer", "collector"},
        "charlie": {"level_10", "treasure_hunter",
                    "boss_slayer", "speed_demon", "perfectionist"}
    }
    achievement_tracker(players)
    print(f"Alice vs Bob common:"
          f"{players['alice'].intersection(players['bob'])}")
    print(f"Alice unique: {players['alice'].difference(players['bob'])}")
    print(f"Bob unique: {players['bob'].difference(players['alice'])}")
