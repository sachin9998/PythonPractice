# Concept: encapsulation with a property.


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero.")
        self._celsius = value

    def to_fahrenheit(self):
        return (self.celsius * 9 / 5) + 32


def main():
    print("Example 5: Encapsulation with Property")
    print("-" * 40)

    today = Temperature(25)
    print(f"Temperature in Celsius: {today.celsius}")
    print(f"Temperature in Fahrenheit: {today.to_fahrenheit()}")

    print()
    print("Updating temperature...")
    today.celsius = 30
    print(f"New Celsius value: {today.celsius}")

    print()
    print("Trying an invalid temperature:")
    try:
        today.celsius = -300
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
