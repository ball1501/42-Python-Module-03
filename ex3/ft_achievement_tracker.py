import random


ALL_ACHIEVEMENTS = [
            "Crafting Genius",
            "Strategist",
            "World Savior",
            "Speed Runner",
            "Survivor",
            "Master Explorer",
            "Treasure Hunter",
            "Unstoppable",
            "First Steps",
            "Collector Supreme",
            "Hidden Path Finder",
            "Untouchable",
            "Sharp Mind",
            "Boss Slayer"
            ]


def gen_player_achievements() -> set[str]:
    ran_num = random.randint(5, 9)
    ran_sam = random.sample(ALL_ACHIEVEMENTS, ran_num)
    return set(ran_sam)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print()
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    all_ach = alice.union(bob, charlie, dylan)
    print(f"All distinct achievements: {all_ach}")
    print()
    intersec_ach = alice.intersection(bob, charlie, dylan)
    print(f"Common achievements: {intersec_ach}")
    print()
    onlyalice = alice.difference(bob, charlie, dylan)
    onlybob = bob.difference(alice, charlie, dylan)
    onlycharlie = charlie.difference(bob, alice, dylan)
    onlydylan = dylan.difference(bob, charlie, alice)
    print(f"Only Alice has: {onlyalice}")
    print(f"Only Bob has: {onlybob}")
    print(f"Only Charlie has: {onlycharlie}")
    print(f"Only Dylan has: {onlydylan}")
    print()
    set_list = set(ALL_ACHIEVEMENTS)
    print(f"Alice is missing: {set_list.difference(alice)}")
    print(f"Bob is missing: {set_list.difference(bob)}")
    print(f"Charlie is missing: {set_list.difference(charlie)}")
    print(f"Dylan is missing: {set_list.difference(dylan)}")
