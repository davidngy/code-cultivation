#!/usr/bin/env python3


class Plant:
    class Statistic:
        def __init__(self) -> None:
            self._grow: int = 0
            self._age: int = 0
            self._show: int = 0
            self._shade: int = 0

        def grow_call(self):
            self._grow += 1

        def age_call(self):
            self._age += 1

        def show_call(self):
            self._show += 1

        def shade_call(self):
            self._shade += 1

        def show(self):
            print(f"Stats: {self._grow} grow, {self._age} age, {self._show} show")

        def display_shade(self) -> None:
            print(f" {self._shade} shade")

    def __init__(self, name: str, height: float, age_days: int) -> None:
        self._name: str = name
        if not self._validate_height(height):
            self._height: float = 0.0
        else:
            self._height = height
        if not self._validate_age(age_days):
            self._age_days: int = 0
        else:
            self._age_days = age_days
        self._growth: float = 1.5
        self._stats: Plant.Statistic = self.Statistic()

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age_days} days old")
        self._stats.show_call()

    def show_stat(self) -> None:
        self._stats.show()

    def show_shade(self) -> None:
        self._stats.display_shade()

    def grow(self) -> None:
        self._height += self._growth
        self._stats.grow_call()

    def age(self) -> None:
        self._age_days += 1
        self._stats.age_call()

    def set_height(self, height: float) -> None:
        if not self._validate_height(height):
            return
        self._height = height
        print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if not self._validate_age(age):
            return
        self._age_days = age
        print(f"Age updated: {self._age_days} days")

    def get_age(self) -> int:
        return self._age_days

    def get_height(self) -> float:
        return self._height

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown Plant", 0.0, 0)

    def _validate_age(self, age: int) -> bool:
        if age < 0:
            print(f"""{self._name}: Error, age can't be negative
Age update rejected""")
            return False
        return True

    def _validate_height(self, height: float) -> bool:
        if height < 0:
            print(f"""{self._name}: Error, height can't be negative
Height update rejected""")
            return False
        return True

    @staticmethod
    def older_than_a_year(age: int) -> bool:
        return age > 365


class Flower(Plant):
    def __init__(self, name: str, height: float, age_days: int, color: str) -> None:
        super().__init__(name, height, age_days)
        self.color: str = color
        self._has_bloomed: bool = False

    def bloom(self) -> None:
        print(f"[asking the {self._name} to bloom]")
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self._has_bloomed:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet.")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age_days: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age_days)
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide."
        )
        self._stats.shade_call()

    def show_stat(self) -> None:
        super().show_stat()
        super().show_shade()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age_days: int, harvest_season: str
    ) -> None:
        super().__init__(name, height, age_days)
        self.harvest_season: str = harvest_season
        self.nutritional_value: float = 0.0

    def show(self) -> None:
        super().show()
        print(f""" Harvest season: {self.harvest_season}
 Nutritional value: {round(self.nutritional_value)}
""")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5


class Seed(Flower):
    def __init__(self, name: str, height: float, age_days: int, color: str):
        super().__init__(name, height, age_days, color)
        self.nr_of_seeds: int = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.nr_of_seeds}")

    def bloom(self) -> None:
        super().bloom()
        self.nr_of_seeds = 42


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year -> {Plant.older_than_a_year(30)}")
    print(f"Is 400 days more than a year -> {Plant.older_than_a_year(400)}\n")
    print("=== Flower")
    rose: Flower = Flower("Roser", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    rose.show_stat()
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    print("[statistics for Rose]")
    rose.show_stat()
    print("\n=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    oak.show_stat()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    oak.show_stat()
    print("\n=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    sunflower.show_stat()
    print("\n=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    anonymous.show_stat()
