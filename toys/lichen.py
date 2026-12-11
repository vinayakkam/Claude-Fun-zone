"""lichen.py - watch lichen slowly colonise a rock in your terminal.

Each tick is one season. A living patch may spread to a neighbouring bare
cell: easily in spring and autumn, barely at all in winter, when frost
settles on the bare rock. Older patches darken. Cracks in the rock hold
moisture, so that is where things tend to start.

    python lichen.py              # grow until the rock is covered (Ctrl+C to stop)
    python lichen.py --seed 7     # a particular rock
    python lichen.py --fast       # less patience
    python lichen.py --once       # print a single grown rock and exit
"""

import argparse
import os
import random
import sys
import time

W, H = 64, 20
ROCK = "."
CRACK = ":"
AGES = " ,;oO@"  # young -> old
FROST = "*"
SEASONS = (("spring", 0.12), ("summer", 0.05), ("autumn", 0.10), ("winter", 0.015))


def make_rock(rng):
    grid = [[ROCK] * W for _ in range(H)]
    # a few meandering cracks
    for _ in range(rng.randint(2, 4)):
        x, y = rng.randrange(W), rng.randrange(H)
        for _ in range(rng.randint(10, 30)):
            grid[y][x] = CRACK
            x = max(0, min(W - 1, x + rng.choice((-1, 0, 1, 1))))
            y = max(0, min(H - 1, y + rng.choice((-1, 0, 0, 1))))
    return grid


def seed_life(grid, rng):
    age = [[0] * W for _ in range(H)]
    cracks = [(x, y) for y in range(H) for x in range(W) if grid[y][x] == CRACK]
    for x, y in rng.sample(cracks, k=min(3, len(cracks))) or [(W // 2, H // 2)]:
        age[y][x] = 1
    return age


def step(grid, age, rng, tick):
    growth = SEASONS[tick % 4][1]
    births = []
    for y in range(H):
        for x in range(W):
            if not age[y][x]:
                continue
            age[y][x] += 1
            if rng.random() < growth:
                nx = x + rng.choice((-1, 0, 1))
                ny = y + rng.choice((-1, 0, 1))
                if 0 <= nx < W and 0 <= ny < H and not age[ny][nx]:
                    # cracks hold moisture; lichen likes them
                    if grid[ny][nx] == CRACK or rng.random() < 0.6:
                        births.append((nx, ny))
    for x, y in births:
        age[y][x] = 1
    return sum(1 for row in age for a in row if a)


def render(grid, age, tick, covered):
    season = SEASONS[tick % 4][0]
    winter = season == "winter"
    lines = []
    for y in range(H):
        row = []
        for x in range(W):
            a = age[y][x]
            if a:
                row.append(AGES[min(len(AGES) - 1, 1 + a // 120)])
            elif winter and grid[y][x] == ROCK and ((x * 73856093) ^ (y * 19349663) ^ (tick * 83492791)) % 7 == 0:
                row.append(FROST)
            else:
                row.append(grid[y][x])
        lines.append("".join(row))
    pct = 100 * covered / (W * H)
    lines.append(f"year {tick // 4 + 1:4d}, {season:<6}   covered {pct:5.1f}%")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--fast", action="store_true")
    ap.add_argument("--once", action="store_true")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    grid = make_rock(rng)
    age = seed_life(grid, rng)
    delay = 0.02 if args.fast else 0.12

    if args.once:
        tick, covered = 3, 0
        while covered < W * H * 0.7 and tick < 4000:
            tick += 1
            covered = step(grid, age, rng, tick)
        print(render(grid, age, tick, covered))
        return

    tick = 0
    try:
        while True:
            tick += 1
            covered = step(grid, age, rng, tick)
            sys.stdout.write("\x1b[H\x1b[2J" + render(grid, age, tick, covered) + "\n")
            sys.stdout.flush()
            if covered == W * H:
                print("the rock is soft and green now.")
                break
            time.sleep(delay)
    except KeyboardInterrupt:
        print("\nleft it growing.")


if __name__ == "__main__":
    if os.name == "nt":
        os.system("")  # enable ANSI escapes on Windows terminals
    main()
