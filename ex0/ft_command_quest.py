import sys


def ft_command_quest() -> None:
    argv = sys.argv
    total_argv = len(argv)
    print("=== Command Quest ===")
    print(f"Program name: {argv[0]}")
    if total_argv == 1:
        print("No arguments provided!")
    else:
        i = 1
        print(f"Arguments received: {total_argv - 1}")
        while i < total_argv:
            print(f"Argument {i}: {argv[i]}")
            i += 1

    print(f"Total arguments: {total_argv}")


if __name__ == "__main__":
    ft_command_quest()
