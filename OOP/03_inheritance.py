# Concept: inheritance and method overriding.


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

    def move(self):
        print(f"{self.name} moves around.")


class Dog(Animal):
    def speak(self):
        print(f"{self.name} says: Woof!")


class Bird(Animal):
    def speak(self):
        print(f"{self.name} says: Chirp!")

    def move(self):
        print(f"{self.name} flies in the sky.")


def main():
    print("Example 3: Inheritance")
    print("-" * 24)

    dog = Dog("Bruno")
    bird = Bird("Mithu")

    print("Dog object:")
    dog.speak()
    dog.move()

    print()
    print("Bird object:")
    bird.speak()
    bird.move()


if __name__ == "__main__":
    main()
