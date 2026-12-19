#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int | float, day: int) -> None:
        self._name: str = name if isinstance(name, str) else 'Default Name'
        if self._is_valid_height(height):
            self._height: float = float(height)
        else:
            self._height = 0.0
        self._day: int = day if self._is_valid_age(day) else 0

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._day} days old")

    def grow(self) -> None:
        initial_height: float = self._height
        for i in range(1, 8):
            self.height = round(self._height + 0.8, 1)
            self.age()
            print(f"=== Day {i} ===")
            self.show()
        print(f"Growth this week: {round(self._height - initial_height, 1)}cm")

    def age(self) -> None:
        self._day += 1

    def set_height(self, new_height: float) -> None:
        if self._is_valid_height(new_height):
            self._height = float(new_height)
            print(f"Height updated: {self._height}cm")
        else:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")

    def set_age(self, new_day: int) -> None:
        if self._is_valid_age(new_day):
            self._day = new_day
            print(f"Age updated: {self._day} days")
        else:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._day

    @staticmethod
    def _is_valid_height(height: float) -> bool:
        if height >= 0:
            return True
        else:
            return False

    @staticmethod
    def _is_valid_age(day: int) -> bool:
        if day >= 0:
            return True
        else:
            return False


def main() -> None:
    print("=== Garden Factory Output ===")
    rose: Plant = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
