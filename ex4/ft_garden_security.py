#!/usr/bin/env python3

class Plant:
    def __init__(
        self, name: str,
        height: float,
        age: int,
        growth_rate: float = 0.8
    ) -> None:
        self._name: str = name
        self._height = float(height) if height >= 0 else 0
        self._age = age if age >= 0 else 0
        self._growth_rate: float = growth_rate

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self) -> None:
        self._age += 1

    def set_height(self, new_height: float) -> bool:
        if new_height >= 0:
            self._height = float(new_height)
            print(f"Height updated: {self._height}cm")
            return True
        else:
            print(f"{self._name}: Error, height can't be negative")
            return False

    def set_age(self, new_age: int) -> bool:
        if new_age >= 0:
            self._age = new_age
            print(f"Age updated: {self._age} days")
            return True
        else:
            print(f"{self._name}: Error, age can't be negative")
            return False

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age


def main() -> None:
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose: Plant = Plant("Rose", 15.0, 10)
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    if not rose.set_height(-1):
        print("Height update rejected")
    if not rose.set_age(-1):
        print("Age update rejected")
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
