def greet(name: str) -> str:
    return "Hello " + name

def add_numbers(a: int, b: int) -> int:
    return a + b


class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def is_adult(self) -> bool:
        return self.age >= 18
    
def average(numbers: list[float]) -> float:
    if len(numbers) == 0:
        raise ValueError("List cannot be empty")
    return sum(numbers) / len(numbers)

def safe_divide(a: float, b: float) -> float | None:
    if b == 0:
        return None
    return a / b

if __name__ == "__main__":
    print(greet("John"))
    print(add_numbers(5, 10))
    print(average([1, 2, 3, 4, 5]))
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))

