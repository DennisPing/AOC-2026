from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True, slots=True)
class Point:
    r: int
    c: int

def part1(grid: list[str]) -> int:
    n = len(grid)
    m = len(grid[0])
    count = 0

    for r, row in enumerate(grid[:-1]):
        for c, val in enumerate(row[:-1]):
            if val == "#":
                # Get all other # offsets to the right of it
                for offset, char in enumerate(grid[r][c:]):
                    if char == "#" and offset != 0:
                        if in_bounds(r, c, n, m, offset) and is_square(grid, r, c, offset):
                            # print(f"Found square at: ({r}, {c})")
                            count += 1
    return count

def in_bounds(r: int, c: int, n: int, m: int, offset: int) -> bool:
    return r+offset < n and c+offset < m

def is_square(grid: list[str], r: int, c: int, offset: int) -> bool:
    return grid[r][c+offset] == "#" and grid[r+offset][c] == "#" and grid[r+offset][c+offset] == "#"

def part2(grid: list[str]) -> int:
    # Cache all the # positions
    points: set[Point] = {
        Point(r,c)
        for r, row in enumerate(grid)
        for c, char in enumerate(row)
        if char == "#"
    }

    count = 0
    while points:
        p1 = points.pop()
        for p2 in points:
            # Find offsets
            dr = p2.r - p1.r
            dc = p2.c - p1.c

            # Check 2 hypothetical points, look 90 deg clockwise
            p3 = Point(p1.r + dc, p1.c - dr)
            p4 = Point(p2.r + dc, p2.c - dr)

            if p3 in points and p4 in points:
                count += 1
    return count

def parse_input(filename: str) -> list[str]:
    return Path(filename).read_text().splitlines()

def main() -> None:
    grid = parse_input("input.txt")
    print(part1(grid))
    print(part2(grid))

if __name__ == "__main__":
    main()