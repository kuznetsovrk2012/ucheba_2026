# # Простая функция приветствия
# def greet(name):
#     message = "Hello, " + name + "!"
#     return message
#
# # Используем функцию
# result = greet("Alice")
# print(result)  # Hello, Alice!
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width  # ширина
#         self.height = height  # высота
#
#     def area(self):
#         return self.width * self.height
#
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
#
# # Создаем прямоугольники
# rect1 = Rectangle(5, 3)
# rect2 = Rectangle(10, 4)
#
# print(f"Area: {rect1.area()}")  # Площадь: 15
# print(f"Perimeter: {rect2.perimeter()}")  # Периметр: 28

class Calculate:
    def __init__ (self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    def summa(self):
        return self.num1 * self.num2


if __name__ == '__main__':
    a  = Calculate(10, 10)
    print(f"Умножение: {a.summa()}")