import random

class TestObject:
    def __init__(self, name, value1, value2):
        self.name = name
        self.value1 = value1
        self.value2 = value2
        self.random_attr = random.randint(1, 100)

def create_and_manipulate_objects():
    # Create two objects
    obj1 = TestObject("Alpha", 10, 20)
    obj2 = TestObject("Beta", 10, 20)

    # Manipulate obj1
    obj1.value1 = 15
    obj1.random_attr = 99

    # Assert equality of certain attributes
    assert obj1.name == obj2.name, "Names should be equal"
    assert obj1.value2 == obj2.value2, "Value2 should be equal"

    # Check if the random attribute is different (which is likely)
    assert obj1.random_attr != obj2.random_attr, "Random attributes should likely be different"

    # Test a case where we force equality for testing purposes
    obj3 = TestObject("Gamma", 5, 5)
    obj4 = TestObject("Gamma", 5, 5)
    assert obj3.value1 == obj4.value1, "Forced equality check failed"

    print("All assertions passed successfully.")

if __name__ == '__main__':
    create_and_manipulate_objects()
