# Code Organization

Learn to structure code with functions and classes. As programs grow, organization becomes critical.

## Functions

A function does one specific thing. It takes inputs, processes them, and returns a result.
```python
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count

result = calculate_average([85, 90, 78])
```

Good functions:
- Have clear, descriptive names
- Do one thing well
- Accept parameters (don't use globals)
- Return values (don't just print)
- Are short enough to understand quickly

## Classes

A class is a blueprint for creating objects. It groups related data and the functions that work with that data.
```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name}"

student = Student("David", 20)
print(student.introduce())
```

Classes help when:
- You have related data that belongs together
- You need multiple instances with the same structure
- Operations naturally belong to the data

## Problems in This Section

### utilities.py
Build a library of reusable functions. Practice writing clean, single-purpose functions.

### library.py
Create a library management system with Book, Member, and Library classes.

### data_processor.py
Build a flexible system that chains operations together. Combines functions and classes.

## What You're Learning

- Breaking code into reusable pieces
- Writing functions that do one thing well
- Designing classes that group related functionality
- When to use functions vs classes
- Creating code that others can understand and use

This is where programming starts to feel like building with blocks instead of writing from scratch every time.