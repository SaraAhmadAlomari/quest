import sys
import math


def coordinate_system() -> None:
    spawn_point = (10, 20, 5)
    origin_point = (0, 0, 0)
    x2, y2, z2 = spawn_point
    x1, y1, z1 = origin_point
    print("=== Game Coordinate System ===\n")
    print(f"Position created: {spawn_point}")
    print(
        f"Distance between {origin_point} and {spawn_point}: "
        f"{math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2):.2f}"
    )

    if len(sys.argv) > 1:
        for point in sys.argv[1:]:
            try:
                t_point = tuple(int(c) for c in point.split(','))
                x2, y2, z2 = t_point
                print(f'\nParsing coordinates: "{point}"')
                print(f"Parsed position: {t_point}")
                print(
                    f"Distance between {origin_point} and {t_point}: "
                    f"{math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2):.2f}"
                )
                print("Unpacking demonstration:")
                print(f"Player at x={x2}, y={y2}, z={z2}")
                print(f"Coordinates: X={x2}, Y={y2}, Z={z2}")
            except ValueError as e:
                print(f'\nParsing invalid coordinates: "{point}"')
                print(f"Error parsing coordinates: {e}")
                print(f"Error details - Type: {type(e)}, Args: {e.args}")


if __name__ == "__main__":
    coordinate_system()
