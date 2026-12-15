#!/usr/bin/env python3

class Plant:
    class Statistic:
        def __init__(self) -> None:
            self._grow: int = 0
            self._age: int = 0
            self._show: int = 0

        def grow_call(self):
            self._grow += 1

        def age_call(self):
            self._age += 1

        def show_call(self):
            self._show += 1

        def show(self):
            print(f"Stats: {self._grow} grow, {self._age} age, {self._show} show")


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
        self._growth: float = 2.1
        self._stats: Plant.Statistic = Plant.Statistic()

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age_days} days old")

    def grow(self) -> None:
        self._height += self._growth

    def age(self) -> None:
        self._age_days += 1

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

    def create_anonymous(self) -> None:
        self._name = "Unkown Plant"
        self._age_days = 0
        self._height = 0.0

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
        if age > 365:
            return True
            return False

class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        color: str
    ) -> None:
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
        self,
        name: str,
        height: float,
        age_days: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age_days)
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")



class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        harvest_season: str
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

       self.nutritional_value += 0.5

class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        color: str,
        has_bloomed: bool,
        super().__init__(name, height, age_days, color, has_bloomed)
        self.nr_of_seeds: int = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.nr_of_seeds}")
