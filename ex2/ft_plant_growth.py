class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.the_age = age

    def grow(self, height_cm: int) -> None:
        self.height += height_cm

    def age(self, days: int) -> None:
        self.the_age += days

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.the_age} days old"


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("sunflower", 30, 35)
    print("=== Day 1 ===")
    print(rose.get_info())
    print(sunflower.get_info())
    print("=== Day 7 ===")
    initial_height_rose = rose.height
    initial_height_sunflower = sunflower.height
    rose.grow(6)
    rose.age(6)
    sunflower.grow(6)
    sunflower.age(6)
    print(rose.get_info())
    print(f"Growth this week: +{rose.height - initial_height_rose}cm")
    print(sunflower.get_info())
    print(f"Growth this week: +"
          f"{sunflower.height - initial_height_sunflower}cm")
