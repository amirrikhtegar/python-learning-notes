
#? for typehint read this: mypy.readthedocs.io

# * dataclass 3.7+

# in dataclass is 

from dataclasses import dataclass, InitVar
from typing import ClassVar

@dataclass()# or in () frozen=True
class Person:
    name : str
    family : str
    age : int = None
    gender : InitVar[str]
    cl : ClassVar[int] = 10 #? class_attr

    def __post_init__(self, gender):
        if self.age < 0:
            self.age = None

        if gender == "man":
            self.name += "= O->"
        elif gender == "woman":
            self.name += "= O-+"
        else:
            self.name += "= +-O->"

p = Person(name="amir", family="rikhtegarzadeh", age=-3, gender="man")
# or :p = Person("amir", "rikhtegarzadeh", 19)
print(p.name)
print(p.family)
print(p.age)
print(p)

