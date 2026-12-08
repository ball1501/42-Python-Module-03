from typing import Generator
import random

players = ["alice", "bob", "charlie", "dylan"]
acts = ["run", "eat", "sleep", "grab", "climb"]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        pair = (random.choice(players), random.choice(acts))
        yield pair


def consume_event(
        n: list[tuple[str, str]]) -> Generator[tuple[str, str], None, None]:
    while len(n) > 0:
        ran_box = random.randint(0, len(n) - 1)
        gen_box = n.pop(ran_box)
        yield gen_box


if __name__ == "__main__":
    gen = gen_event()
    print("=== Game Data Stream Processor ===")
    for ev in range(1000):
        player, act = next(gen)
        print(f"Event {ev}: Player {player} did action {act}")

    box: list[tuple[str, str]] = []
    for _ in range(10):
        box.append(next(gen))
    print(f"Built list of 10 events: {box}")

    for event in consume_event(box):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {box}")
