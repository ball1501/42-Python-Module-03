import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    av_list = sys.argv
    av: list[int] = []
    for a in av_list[1:]:
        try:
            av.append(int(a))
        except ValueError:
            print(f"Invalid parameter: '{a}'")
    if len(av) == 0:
        print(
            "No scores provided. Usage: "
            f"python3 {av_list[0]} "
            "<score1> <score2> ..."
            )
    else:
        print(f"Scores processed: {av}")
        print(f"Total players: {len(av)}")
        print(f"Total score: {sum(av)}")
        print(f"Average score: {sum(av) / len(av)}")
        print(f"High score: {max(av)}")
        print(f"Low score: {min(av)}")
        print(f"Score range: {max(av) - min(av)}")


if __name__ == "__main__":
    ft_score_analytics()
