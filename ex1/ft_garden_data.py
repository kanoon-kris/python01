#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, day: int) -> None:
        self.name: str = name
        self.height: float = height
        self.day: int = day

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.day} days old")


def main() -> None:
    rose: Plant = Plant("Rose", 25, 30)
    sunflower: Plant = Plant("Sunflower", 80, 45)
    cactus: Plant = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    main()
