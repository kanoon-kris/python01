#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, day):
        self.name = name
        self.height = height
        self.day = day

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.day} days old")


def main():
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    main()
