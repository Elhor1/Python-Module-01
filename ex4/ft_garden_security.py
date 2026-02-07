class SecurePlant:
    def __init__(self, name: str) -> None:
        self.name = name
        self._height = 0
        self._age = 0
        print("Plant created:", self.name)

    def set_height(self, new_height: int) -> None:
        if new_height >= 0:
            self._height = new_height
            print(f"Height updated: {self._height}cm [OK]")
        else:
            print(f"\nInvalid operation attempted: height {new_height}cm"
                  f" [REJECTED]")
            print("Security: Negative height rejected")

    def set_age(self, new_age: int) -> None:
        if new_age >= 0:
            self._age = new_age
            print(f"Age updated: {self._age} days [OK]")
        else:
            print(f"\nInvalid operation attempted: age {new_age} days"
                  f" [REJECTED]")
            print("Security: Negative age rejected")

    def get_height(self) -> int:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_info(self) -> None:
        print(f"\nCurrent plant: {self.name} ({self._height}cm, {self._age}"
              f" days)")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = SecurePlant("Rose")
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-5)
    rose.get_info()
