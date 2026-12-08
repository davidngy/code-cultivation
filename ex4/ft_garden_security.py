#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self._name: str = name
        self._height: float = height
        self._age_days: int = age_days
        self._growth: float = 0

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age_days} days old")

    def grow(self) -> None:
        self._height += 0.8
        self._growth += 0.8

    def age(self) -> None:
        self._age_days += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"""{self._name}: Error, height can't be negative
            Height update rejected""")
        self._height += height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"""{self._name}: Error,age can't be negative
            Age update rejected""")
        self._age_days += age
    
    def get_age(self) -> int:
        return self._age_days
        
    def get_height(self) -> float:
        return self._height

if __name__ == "__main__":
    rose: Plant = Plant("Rose", 25.0, 5);
    rose.show()

