#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, day: int) -> None:
        self.name: str = name
        self.height: float = height
        self.day: int = day

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.day} days old")

    def grow(self) -> None:
        height_0: float = self.height
        for i in range(1, 8):
            self.height = round(self.height + 0.8, 1)
            self.age()
            print(f"=== Day {i} ===")
            self.show()
        print(f"Growth this week: {round(self.height - height_0, 1)}cm")

    def age(self) -> None:
        self.day += 1


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 25.0, 30)
    rose.show()
    rose.grow()


if __name__ == "__main__":
    main()
