from pathlib import Path
from collections import Counter

map = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}
n = len(map)

def calc_dist(a: str, b: str) -> int:
    if a == b:
        return n
    return (map[b] - map[a]) % n

def part1(path: str) -> int:
    curr = 'r'
    total = 0
    for char in path:
        dist = calc_dist(curr, char)
        total += dist
        curr = char
    return total

def part2(path: str) -> int:
    counts = Counter(path)
    new_path = ""
    for char in "rvbgyo":
        n = counts[char]
        new_path += char*n
    return part1(new_path)

def parse_input(filename: str) -> str:
    return Path(filename).read_text().strip()

def main() -> None:
    path = parse_input("input.txt")
    print(part1(path))
    print(part2(path))

if __name__ == "__main__":
    main()