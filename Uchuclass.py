# class Cat:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = "черный"
# class Cat:
#     species = "кот"
# class Cat:
#     def __init__(self, name):
#         self.name = name
#     def __str__(self):
#         return f"Кот по имени {self.name}"
# cat = Cat("Барсик")
# print(cat)
#     def __init__(self, name):
#         self.name = name
# cat1 = Cat("Барсик")
# print(cat1.species)
# class School:
#     students_count = 0
#     def __init__(self):
#         School.students_count +=1
#     @classmethod
#     def show_count(cls):
#         print("Всего учеников:", cls.students_count)
# s1 = School()
# s2 = School()
# s3 = School()
# School.show_count()
# print("Hello world")
class Animal:
    def speak(self):
        print("Животное издает звук")
class Dog(Animal):
    def speak(self):
        print("Gav")
    pass
dog = Dog()
dog.speak()