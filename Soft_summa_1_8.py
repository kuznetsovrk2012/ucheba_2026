#
# class Calc:
#     def zaprosnum(self):
#         self.num1 = int(input())
#         self.num2 = int(input())
#     def zapros(self):
#         delenieumnojenie = input()
#         if delenieumnojenie == "*":
#             print(self.num1*self.num2)
#         if delenieumnojenie == "/":
#             print(self.num1/self.num2)
#         if delenieumnojenie == "+":
#             print(self.num1+self.num2)
#         if delenieumnojenie == "-":
#             print(self.num1-self.num2)
# calc = Calc()
# calc.zaprosnum()
# calc.zapros()
# class Example:
#
#     def normal(self):
#         print("Обычный метод")
#
#     @classmethod
#     def class_method(cls):
#         print("Метод класса")
#
#     @staticmethod#     def static_method():
#         print("Статический метод")
# obj = Example()
# obj.normal()
# Example.class_method()
# Example.static_method()
##################################################### isinstance() vs issubclass() это если дог наследовал анимал, то мы можеи написать(проверка наследования) print(issubclass(Animal, Dog))  # False

x = []
print(bool(x))
###### В питоне фолс = пустые списки кортежи строка если это также 0 или отрецательное число
for n in range(1, 1000):
    if n % 3 == 1 and n % 4 == 2 and n % 5 == 3:
        print(n)
        break