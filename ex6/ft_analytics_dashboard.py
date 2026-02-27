def analytics_dashboard() -> None:
    print("=== Game Analytics Dashboard ===")

    players_list = [
        {
            "name": "alice", "score": 2300, "active_status": True,
            "region": "central",
            "achievements": ["First Kill", "Level_10", "Boss_Slayer"]
        },
        {
            "name": "bob", "score": 4300, "active_status": True,
            "region": "central",
            "achievements": ["First Kill", "Found Treasure", "Leveled Up"]
        },
        {
            "name": "charlie", "score": 1200, "active_status": False,
            "region": "east",
            "achievements": ["First Kill", "Killed Monster"]
        },
        {
            "name": "diana", "score": 3500, "active_status": False,
            "region": "north",
            "achievements": ["Leveled Up", "Found Treasure", "First Kill"]
        },
        {
            "name": "eve", "score": 1500, "active_status": True,
            "region": "north",
            "achievements": ["First Kill", "Level_10"]
        },
    ]

    print("\n=== List Comprehension Examples ===")
    high_players = [p['name'] for p in players_list if p['score'] > 2000]
    score_doubled = [p['score'] * 2 for p in players_list]
    active_players = [p['name'] for p in players_list if p['active_status']]

    print(f"High scorers ( > 2000): {high_players}")
    print(f"Scores doubled: {score_doubled}")
    print(f"Active players: {active_players}")

    print("\n=== Dict Comprehension Examples ===")
    player_score = {p['name']: p['score'] for p in players_list}
    achievement_count = {p['name']: len(p['achievements'])
                         for p in players_list}

    all_cats = [
        "high" if p['score'] > 3000 else "medium"
        if p['score'] > 1500 else "low" for p in players_list
    ]
    score_categories = {cat: all_cats.count(cat) for cat in set(all_cats)}

    print(f"Player scores: {player_score}")
    print(f"Score categories: {score_categories}")
    print(f"Achievement counts: {achievement_count}")

    print("\n=== Set Comprehension Examples ===")
    unique_players = {p['name'] for p in players_list}
    unique_achievements = {
        ach for p in players_list for ach in p['achievements']
    }
    regions = {p['region'] for p in players_list}

    print(f"Unique players: {unique_players}")
    print(f"Unique achievements: {unique_achievements}")
    print(f"Active regions: {regions}")

    print("\n=== Combined Analysis ===")
    avg_score = sum(player_score.values()) / len(player_score)
    top_performer = sorted(
        players_list,
        key=lambda p: (p['score'], len(p['achievements'])),
        reverse=True
    )[0]

    print(f"Total players: {len(unique_players)}")
    print(f"Total unique achievements: {len(unique_achievements)}")
    print(f"Average score: {avg_score:.2f}")
    print(
        f"Top performer: {top_performer['name']} "
        f"({top_performer['score']} points, "
        f"{len(top_performer['achievements'])} achievements)"
    )


if __name__ == "__main__":
    analytics_dashboard()
