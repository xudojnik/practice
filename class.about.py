''' CLASS
    (1) What is class
    (2) ordinary vs static properties
    (3) special methods
'''

print("==== What is class ===")
# class - blueprint for object creation!
# structure > state | constructor | method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do!")

    def say_age(self):
        print(f"{self.name} says I am {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed!")


Person1 = Person("Justin", 25)
Person2 = Person("Martin", 35)
Person3 = Person("John", 22)

# ordinary state
print("Person1.name:", Person1.name)

# ordiary method
Person1.introduce()
Person2.say_age()


print("==== ordinary vs static properties ====")

# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()
