#!/usr/bin/env python3

class Plant:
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
        self._growth: float = 0

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age_days} days old")

    def grow(self) -> None:
        self._height += 0.8
        self._growth += 0.8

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 25.0, 5)
    print("Plant created: ", end="")
    rose.show()
    rose.set_height(34.43)
    rose.set_age(54)

    rose.set_height(-34.43)
    rose.set_age(-54)

    print("Current state: ", end="")
    rose.show()
