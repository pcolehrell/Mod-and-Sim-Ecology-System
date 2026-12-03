"""A fun little random generator trick.

Run it with:  python test.py
"""

import random

ADJECTIVES = ["Sleepy", "Turbo", "Grumpy", "Sparkly", "Sneaky", "Wobbly", "Mighty"]
ANIMALS = ["Otter", "Badger", "Falcon", "Hedgehog", "Llama", "Squid", "Fox"]


def creature_name(rng):
    """Build a random creature name like 'Turbo Hedgehog #42'."""
    return f"{rng.choice(ADJECTIVES)} {rng.choice(ANIMALS)} #{rng.randint(1, 99)}"


def estimate_pi(rng, darts=100_000):
    """Throw random darts at a square and count how many land inside the circle."""
    inside = sum(1 for _ in range(darts) if rng.random() ** 2 + rng.random() ** 2 <= 1)
    return 4 * inside / darts


def main():
    # The trick: the same seed always gives the same "random" results.
    print("Seed 42, twice in a row:")
    for _ in range(2):
        rng = random.Random(42)
        print("  ", [creature_name(rng) for _ in range(3)])

    print("\nNo seed, so different every run:")
    rng = random.Random()
    print("  ", [creature_name(rng) for _ in range(3)])

    print(f"\nEstimating pi with random darts: {estimate_pi(rng):.4f}")


if __name__ == "__main__":
    main()
