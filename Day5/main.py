from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True, slots=True)
class Button(ABC):
    @abstractmethod
    def press(self, value: int) -> int: ...

@dataclass(frozen=True, slots=True)
class Oct(Button):
    def press(self, value: int) -> int:
        octal = f"{int(value):o}" # This comes out as a str
        return int(octal)

@dataclass(frozen=True, slots=True)
class Bksp(Button):
    def press(self, value: int) -> int:
        return value // 10

@dataclass(frozen=True, slots=True)
class Append(Button):
    tail: int

    def press(self, value: int) -> int:
        combined = f"{value}{self.tail}"
        return int(combined)

@dataclass(frozen=True, slots=True)
class Multiply(Button):
    factor: int

    def press(self, value: int) -> int:
        return value * self.factor

@dataclass(frozen=True, slots=True)
class Divide(Button):
    divisor: int

    def press(self, value: int) -> int:
        return value // self.divisor

@dataclass(frozen=True, slots=True)
class Replace(Button):
    old: str
    new: str

    def press(self, value: int) -> int:
        new_val = str(value).replace(self.old, self.new)
        return int(new_val)

def part1(buttons: list[Button]):
    outputs: set[int] = {0}

    # Press only 1 button
    for btn in buttons:
        value = 0
        value = btn.press(value)
        outputs.add(value)

    # Press 2 buttons
    for btn1 in buttons:
        for btn2 in buttons:
            value = 0
            value = btn1.press(value)
            value = btn2.press(value)
            outputs.add(value)

    # Press 3 buttons
    for btn1 in buttons:
        for btn2 in buttons:
            for btn3 in buttons:
                value = 0
                value = btn1.press(value)
                value = btn2.press(value)
                value = btn3.press(value)
                outputs.add(value)

    total = sum(outputs)
    return total

def part2(buttons: list[Button]):
    outputs: set[int] = {0}
    frontier: set[int] = {0}

    # Queue based BFS is not needed here. There are no branches of differing length.
    # Since every branch is the same length, we can use frontier based BFS. Aka: layered expansion.

    # Keep on trying until frontier is empty
    while frontier:
        next_frontier: set[int] = set()
        for value in frontier:
            for btn in buttons:
                next_value = btn.press(value)
                if count_digits(next_value) > 4:
                    next_value = value
                if next_value not in outputs:
                    outputs.add(next_value)
                    next_frontier.add(next_value)
        # Add the next frontier
        # Eventually, outputs will fill up and there will be no more frontiers to explore
        frontier = next_frontier
    return sum(outputs)

def count_digits(value: int) -> int:
    return len(str(abs(value)))

def parse_input(filename: str) -> list[Button]:
    raw_line = Path(filename).read_text().split(" ")
    line = [part[1:-1] for part in raw_line]

    buttons: list[Button] = []
    for element in line:
        if element == "oct":
            buttons.append(Oct())
        elif element == "bksp":
            buttons.append(Bksp())
        elif element.isdigit():
            buttons.append(Append(int(element)))
        elif element[0] == "*":
            buttons.append(Multiply(int(element[1:])))
        elif element[0] == "/":
            buttons.append(Divide(int(element[1:])))
        elif "->" in element:
            old, new = element.split("->")
            buttons.append(Replace(old, new))
        else:
            raise ValueError(f"Unknown element {element}")
    return buttons

def main() -> None:
    buttons = parse_input("input.txt")
    print(part1(buttons))
    print(part2(buttons))

if __name__ == "__main__":
    main()