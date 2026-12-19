# ASCII City Skyline Generator
# Seeded buildings, lit windows, rooftops, moon and stars.
import random

class Building:
    def __init__(self, x, width, height, rng):
        self.x = x
        self.width = width
        self.height = height
        self.roof = rng.choice(["flat", "flat", "antenna", "stepped", "tower"])
        self.windows = {}
        for r in range(1, height):
            for c in range(1, width - 1):
                if (r + c) % 2 == 0:
                    self.windows[(r, c)] = rng.random() < 0.42

    def lit_count(self):
        return sum(1 for v in self.windows.values() if v)

def plan_city(width, rng, max_height):
    buildings, x = [], 0
    while x < width - 6:
        bw = rng.randint(6, 12)
        bw = min(bw, width - x)
        bh = rng.randint(6, max_height)
        buildings.append(Building(x, bw, bh, rng))
        x += bw + rng.choice([0, 1, 1, 2])
    return buildings

def draw_sky(grid, rng, stars=45):
    height, width = len(grid), len(grid[0])
    for _ in range(stars):
        x, y = rng.randrange(width), rng.randrange(max(1, height // 3))
        if grid[y][x] == " ":
            grid[y][x] = rng.choice([".", ".", "*", "+"])
    # Crescent moon in the top-right corner.
    moon = ["  _.._  ", " .    `. ", "(  o    )", " `.    .' ", "  `-..-'  "]
    for r, line in enumerate(moon):
        for c, ch in enumerate(line):
            x = width - 12 + c
            if 0 <= x < width and r < height and ch != " ":
                grid[r][x] = ch

def render(width=76, height=26, seed=21):
    rng = random.Random(seed)
    buildings = plan_city(width, rng, height - 6)
    grid = [[" "] * width for _ in range(height)]
    draw_sky(grid, rng)
    for b in buildings:
        top = height - b.height
        for r in range(top, height):
            for c in range(b.x, min(width, b.x + b.width)):
                grid[r][c] = " "
        for c in range(b.x, min(width, b.x + b.width)):
            grid[top][c] = "_"
        for r in range(top + 1, height):
            if b.x < width:
                grid[r][b.x] = "|"
            if b.x + b.width - 1 < width:
                grid[r][b.x + b.width - 1] = "|"
        for (r, c), lit in b.windows.items():
            y, x = top + r, b.x + c
            if y < height and x < width:
                grid[y][x] = "#" if lit else "."
        cx = b.x + b.width // 2
        if b.roof == "antenna" and top >= 3 and cx < width:
            grid[top - 1][cx] = "|"; grid[top - 2][cx] = "|"
            grid[top - 3][cx] = "*"
        elif b.roof == "tower" and top >= 2:
            for c in range(max(b.x, cx - 2), min(width, cx + 3)):
                grid[top - 1][c] = "="; grid[top - 2][c] = "_"
    grid[-1] = ["="] * width
    return ["".join(row).rstrip() for row in grid], buildings

def statistics(buildings):
    total_windows = sum(len(b.windows) for b in buildings)
    lit = sum(b.lit_count() for b in buildings)
    return {"buildings": len(buildings),
            "tallest": max(b.height for b in buildings),
            "windows": total_windows, "lit": lit,
            "lit_percent": round(100 * lit / max(1, total_windows), 1)}

def main():
    for seed in (21, 99):
        lines, buildings = render(seed=seed)
        print(f"Skyline seed {seed}")
        print("\n".join(lines))
        print(statistics(buildings), "\n")

if __name__ == "__main__":
    main()
