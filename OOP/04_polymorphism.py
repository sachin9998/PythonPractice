# Concept: same method name, different behavior.


class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError("Subclasses must define pay().")


class CreditCard(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card.")


class UPI(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} using UPI.")


class Cash(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} using Cash.")


def make_payment(payment_method, amount):
    payment_method.pay(amount)


def main():
    print("Example 4: Polymorphism")
    print("-" * 25)

    payment_methods = [CreditCard(), UPI(), Cash()]

    for method in payment_methods:
        make_payment(method, 750)


if __name__ == "__main__":
    main()
