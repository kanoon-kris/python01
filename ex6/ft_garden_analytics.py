#!/usr/bin/env python3

class Plant:
    class Stat:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def display(self) -> None:
            print(
                f"Stats: {self._grow} grow, {self._age} age, {self._show} show"
            )

        def count_grow(self) -> None:
            self._grow += 1

        def count_age(self) -> None:
            self._age += 1

        def count_show(self) -> None:
            self._show += 1

    def __init__(
        self, name: str,
        height: float,
        age: int,
        growth_rate: float = 0.8
    ) -> None:
        self._name: str = name
        self._height: float = float(height) if height >= 0 else 0
        self._age: int = age if age >= 0 else 0
        self._growth_rate: float = growth_rate
        self._stat: Plant.Stat = self.Stat()

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        self._stat.count_show()

    def grow(self, new_height: float | None = None) -> None:
        if new_height:
            self.set_height(new_height)
        else:
            self._height += self._growth_rate
        self._stat.count_grow()

    def age(self, new_age: int | None = None) -> None:
        if new_age:
            self.set_age(new_age)
        else:
            self._age += 1
        self._stat.count_age()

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

    @staticmethod
    def is_age_older_than_a_year(age: int) -> bool:
        return (age > 360)

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def display_stat(self) -> None:
        self._stat.display()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        growth_rate: float = 0.8
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._is_blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    class Stat(Plant.Stat):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def display(self) -> None:
            print(
                f"Stats: {self._grow} grow, {self._age} age, {self._show} show"
            )
            print(f" {self._shade} shade")

        def display_shade_stat(self) -> None:
            print(f" {self._shade} shade")

        def count_shade(self) -> None:
            self._shade += 1

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
        growth_rate: float = 0.8
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self._trunk_diameter = trunk_diameter
        self._stat: Tree.Stat = self.Stat()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of"
            f" {self._height}cm long and {self._trunk_diameter}cm wide."
        )
        self._stat.count_shade()


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: int,
        growth_rate: float = 0.8
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def age(self, new_age: int | None = None) -> None:
        super().age(new_age)
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        growth_rate: float = 0.8
    ) -> None:
        super().__init__(name, height, age, color, growth_rate)
        self._seed_count: int = 0

    def grow(self, new_height: float | None = None) -> None:
        super().grow(new_height)
        self._seed_count = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seed_count}")


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        "Is 30 days more than a year? ->",
        Plant.is_age_older_than_a_year(30)
    )
    print(
        "Is 400 days more than a year? ->",
        Plant.is_age_older_than_a_year(400)
    )
    print()
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    rose.display_stat()
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    rose.display_stat()
    print()
    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistic for Oak]")
    oak.display_stat()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    oak.display_stat()
    print()
    print("=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.bloom()
    sunflower.grow(110.0)
    sunflower.age(65)
    sunflower.show()
    print("[statistics for Sunflower]")
    sunflower.display_stat()
    print()
    print("=== Anonymous")
    no_name: Plant = Plant.anonymous()
    no_name.show()
    print("[statistics for Unknown plant]")
    no_name.display_stat()


if __name__ == "__main__":
    main()
