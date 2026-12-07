#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age_days: int = age_days
        self.growth: float = 0;

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, {self.age_days} days old")
    
    def grow(self) -> None:
        self.height += 0.8 
        self.growth += 0.8

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    rose: Plant = Plant("rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.growth:.1f}cm")
