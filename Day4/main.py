from pathlib import Path

def part1(barcodes: list[str]) -> int:
    # print(barcodes)
    total = 0
    for barcode in barcodes:
        # Try every chunk size until we get a complete match
        for n in range(1, len(barcode)+1):
            subseqs = chunkify(barcode, n)
            if test_seq(subseqs):
                total += n
                break
    return total

def part2(barcodes: list[str]) -> int:
    # Build the 1 long barcode
    barcode = "".join(barcodes)
    pad = len(barcode) * '?'
    barcode += pad

    # Try every chunk size until we get a complete match
    for n in range(1, len(barcode)//2+1):
        subseqs = chunkify(barcode, n)
        if test_seq(subseqs):
            return n
    return -1


def chunkify(barcode: str, n: int) -> list[str]:
    return [barcode[i:i+n] for i in range(0, len(barcode), n)]

def test_seq(subseqs: list[str]) -> bool:
    # Brute force check every seq against each other
    for i, seq1 in enumerate(subseqs):
        for _, seq2 in enumerate(subseqs[i+1:]):
            if not matches(seq1, seq2, '?'):
                return False
    return True

def matches(word1: str, word2: str, wildcard: str) -> bool:
    for x, y in zip(word1, word2):
        if x != y and x != wildcard and y != wildcard:
            return False
    return True

def parse_input(filename: str) -> list[str]:
    return Path(filename).read_text().splitlines()

def main() -> None:
    barcodes = parse_input("input.txt")
    print(part1(barcodes))
    print(part2(barcodes))

if __name__ == "__main__":
    main()