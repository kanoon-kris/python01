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
    initial_height = 25.0
    rose: Plant = Plant("Rose", initial_height, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.get_height() - initial_height:.1f}cm")


if __name__ == "__main__":
    main()
