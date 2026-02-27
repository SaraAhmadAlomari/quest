import sys


def score_analytics() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print(f"No scores provided. Usage: python3 "
              f"{sys.argv[0]} <score1> <score2> ...")
    else:
        scores = []
        for arg in sys.argv[1:]:
            try:
                score = int(arg)
                scores.append(score)
            except ValueError:
                print(f"'{arg}' -> Not a valid number ✗")

        if scores:
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
        else:
            print("No valid scores to analyze.")


if __name__ == "__main__":
    score_analytics()
