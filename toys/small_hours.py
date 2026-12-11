"""small_hours.py - a three-line poem grown from a seed.

The same seed always gives the same poem, so if you like one you can come
back for it.

    python small_hours.py          # today's poem (seeded by the date)
    python small_hours.py moss     # the poem for "moss"
    python small_hours.py --many 5 # five poems for today
"""

import datetime
import hashlib
import random
import sys

THINGS = [
    "the kettle", "a moth", "the tide", "my shadow", "the old fence",
    "a paper boat", "the lichen", "one streetlight", "the river", "a sparrow",
    "the slow clock", "a cold stone", "the last train", "warm bread",
    "the far hill", "a loose thread", "the lantern", "rain on tin",
]
DOINGS = [
    "keeps its own small time", "forgets which way is north",
    "leans toward the light", "hums under its breath",
    "counts what the wind took", "is almost asleep",
    "waits without waiting", "turns over once, gently",
    "remembers being sand", "carries the whole sky in a puddle",
    "is learning to be still", "has nowhere it must be",
]
CODAS = [
    "and that is enough.", "nobody needs to watch.", "the hours go soft.",
    "even the dust is kind.", "somewhere, a door unlatches.",
    "the world is mostly listening.", "it will still be here tomorrow.",
    "all of it, briefly, golden.", "the dark is only resting.",
]


def poem(seed: str) -> str:
    digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()
    rng = random.Random(int(digest, 16))
    a, b = rng.sample(THINGS, 2)
    return "\n".join([
        f"{a} {rng.choice(DOINGS)},",
        f"{b} {rng.choice(DOINGS)} -",
        rng.choice(CODAS),
    ])


def main(argv):
    many = 1
    if "--many" in argv:
        i = argv.index("--many")
        many = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    seed = " ".join(argv) or datetime.date.today().isoformat()
    for n in range(many):
        s = seed if n == 0 else f"{seed}#{n}"
        print(f"~ {s} ~")
        print(poem(s))
        print()


if __name__ == "__main__":
    main(sys.argv[1:])
