#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, day):
        self.name = name
        self.height = height
        self.day = day

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.day} days old")

    def grow(self):
        height_0 = self.height
        for i in range(1, 8):
            self.height = round(self.height + 0.8, 1)
            self.age()
            print(f"=== Day {i} ===")
            self.show()
        print(f"Growth this week: {round(self.height - height_0, 1)}cm")

    def age(self):
        self.day += 1


def main():
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    rose.grow()


if __name__ == "__main__":
    main()
