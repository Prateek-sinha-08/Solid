from dataclasses import dataclass

@dataclass
class Student:
    id: str
    name: str
    roll: int

s = Student("abc", "prateek", 26)
print(f"roll of {s.name} is {s.roll}")