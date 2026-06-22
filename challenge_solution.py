#!/usr/bin/env python3
"""
CodeToAGI — EP43 Challenge Solution
Positive Number Descriptor + Reusable Typed Validator
"""

class Positive:
    """Descriptor that ensures a value is always positive (>= 0)"""
    
    def __set_name__(self, owner, name):
        """Called when the descriptor is assigned to a class attribute"""
        self.private_name = f"_{name}"  # private storage: _price, _age, etc.

    def __get__(self, obj, owner=None):
        """Get the stored value"""
        if obj is None:
            return self  # accessed via class
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        """Validate and store the value"""
        if value < 0:
            raise ValueError(f"{self.private_name[1:]} must be positive (got {value})")
        setattr(obj, self.private_name, value)

    def __delete__(self, obj):
        """Optional: allow deletion"""
        if hasattr(obj, self.private_name):
            delattr(obj, self.private_name)


# Reusable Typed Descriptor (Bonus)
class Typed:
    """Reusable descriptor for type checking"""
    def __init__(self, expected_type):
        self.expected_type = expected_type

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"{self.private_name[1:]} must be {self.expected_type.__name__}, "
                f"got {type(value).__name__}"
            )
        setattr(obj, self.private_name, value)


# Example Classes
class Product:
    price = Positive()
    quantity = Positive()
    name = Typed(str)

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class Person:
    age = Positive()
    name = Typed(str)

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


if __name__ == "__main__":
    print("🚀 CodeToAGI EP43 - Descriptor Challenge Solution\n")

    # Test Product
    try:
        p = Product("Laptop", 999.99, 5)
        print(f"✅ Product created: {p.name} - ${p.price} x {p.quantity}")
        print(f"   Total: ${p.total():.2f}\n")
    except Exception as e:
        print(f"❌ Error: {e}")

    # Test validation
    try:
        p.price = -50      # Should raise ValueError
    except ValueError as e:
        print(f"✅ Validation worked: {e}")

    # Test Person
    try:
        person = Person("Mahaz", 28)
        print(f"✅ Person created: {person.name}, age {person.age}")
    except Exception as e:
        print(f"❌ Error: {e}")

    print("\n🎉 Challenge completed! Descriptors are working correctly.")
    print("Tip: Try attaching Positive() or Typed() to your own classes!")
