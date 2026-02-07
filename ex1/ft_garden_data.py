class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.the_age = age


if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Sunflower", 80, 45)
    plant3 = Plant("Cactus", 15, 120)

    print("=== Garden Plant Registry ===")
    print(f"{plant1.name}: {plant1.height}cm, {plant1.the_age} days old")
    print(f"{plant2.name}: {plant2.height}cm, {plant2.the_age} days old")
    print(f"{plant3.name}: {plant3.height}cm, {plant3.the_age} days old")
