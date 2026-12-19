#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, day: int) -> None:
        self.name: str = name
        self.height: float = height
        self.day: int = day

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.day} days old")

    def grow(self) -> None:
        starting_height: float = self.height
        for i in range(1, 8):
            self.height = round(self.height + 0.8, 1)
            self.age()
            print(f"=== Day {i} ===")
            self.show()
        print(f"Growth this week: {round(self.height - starting_height, 1)}cm")

    def age(self) -> None:
        self.day += 1

    def set_height(self, new_height: float) -> None:
        self.height = new_height

    def set_age(self, new_age: int) -> None:
        self.day = new_age

    def get_height(self) -> float:
        return self.height

    def get_age(self) -> int:
        return self.day


def main() -> None:
    print("=== Garden Factory Output ===")
    rose: Plant = Plant("Rose", 25.0, 30)
    oak: Plant = Plant("Oak", 200.0, 365)
    cactus: Plant = Plant("Cactus", 5.0, 90)
    sunflower: Plant = Plant("Sunflower", 80.0, 45)
    fern: Plant = Plant("Fern", 15.0, 120)
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()


if __name__ == "__main__":
    main()
