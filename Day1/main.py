from pathlib import Path
from collections import Counter

def part1(containers: list[int]) -> int:
    counts = Counter(containers)
    prod = 1
    for id, _ in counts.most_common(3):
        prod *= id
    return prod

def part2(containers: list[int]) -> int:
    counts = Counter(containers)
    prod = 1
    for id, _ in reversed(counts.most_common()[-3:]):
        prod *= id
    return prod

def parse_input(filename: str) -> list[int]:
    lines = Path(filename).read_text().splitlines()
    return [int(line) for line in lines]

def main() -> None:
    containers = parse_input("input.txt")
    print(part1(containers))
    print(part2(containers))

if __name__ == "__main__":
    main()