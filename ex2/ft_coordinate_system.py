import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        input_pos = input(
            "Enter new coordinates as floats"
            " in format 'x,y,z': "
        )
        parts = input_pos.split(",")
        player_pos: list[float] = []

        try:
            a, b, c = parts
        except ValueError:
            print("Invalid syntax")
            continue
        for p in parts:
            try:
                float_part = float(p)
                player_pos.append(float_part)
            except ValueError as e:
                print(f"Error on parameter '{p}':", e)
                break
        else:
            pair = (player_pos[0], player_pos[1], player_pos[2])
            return pair


if __name__ == "__main__":
    try:
        print("=== Game Coordinate System ===")
        print()
        print("Get a first set of coordinates")
        pos = get_player_pos()
        print(f"Got a first tuple: {pos}")
        print(f"It includes: X={pos[0]}, Y={pos[1]}, Z={pos[2]}")
        dis = math.sqrt(pos[0] ** 2 + pos[1] ** 2 + pos[2] ** 2)
        print(f"Distance to center: {round(dis, 4)}")
        print()
        print("Get a second set of coordinates")
        pos2 = get_player_pos()
        dis = math.sqrt(
            (pos2[0] - pos[0]) ** 2
            + (pos2[1] - pos[1]) ** 2
            + (pos2[2] - pos[2]) ** 2)
        print(f"Distance between the 2 sets of coordinates: {round(dis, 4)}")
    except (EOFError, KeyboardInterrupt):
        print("\nBye")
