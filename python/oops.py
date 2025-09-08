# oops.py
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

obj1_pavan = Person("Pavan", 30)
obj2_suresh = Person("Suresh", 25)
print(obj1_pavan.name, obj1_pavan.age)
print(obj2_suresh.name, obj2_suresh.age)