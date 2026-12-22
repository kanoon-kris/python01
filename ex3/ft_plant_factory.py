#!/usr/bin/env python3

class Plant:
    def __init__(
        self, name: str,
        height: float,
        age: int,
        growth_rate: float = 0.8
    ) -> None:
        self._name: str = name
        self._height: float = float(height)
        self._age: int = age
        self._growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self) -> None:
        self._age += 1

    def get_height(self) -> float:
        return self._height


def main() -> None:
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    rose: Plant = Plant("Rose", 25.0, 30)
    rose.show()
    print("Created: ", end="")
    oak: Plant = Plant("Oak", 200.0, 365)
    oak.show()
    print("Created: ", end="")
    cactus: Plant = Plant("Cactus", 5.0, 90)
    cactus.show()
    print("Created: ", end="")
    sunflower: Plant = Plant("Sunflower", 80.0, 45)
    sunflower.show()
    print("Created: ", end="")
    fern: Plant = Plant("Fern", 15.0, 120)
    fern.show()


if __name__ == "__main__":
    main()
