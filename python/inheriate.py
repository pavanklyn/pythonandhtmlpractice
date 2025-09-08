class Father:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_father_inf(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Son(Father):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school

    def show_son_inf(self):
        print(f"Name: {self.name}, Age: {self.age}, School: {self.school}")

obj = Son("Rakesh", 15, "ABC High School")
obj.show_father_inf()
obj.show_son_inf()
print(obj.name, obj.age, obj.school)
print(obj.school)