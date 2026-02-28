# a = ["петя", "вася", "денар"]
# b = [92, 85, 99]
# for a, b in zip(a, b):
#     print(f"{a}: {b} баллов")

# from itertools import zip_longest
# names = ["Петя", "Вася","Динар", "Гриша"]
# scores =  [96, 36, 45]
# for names, scores in zip_longest(names, scores, fillvalue="N/A"):
#     print(f"{names}, {scores}")

# fruits  = ["яблоко", "банан", "хурма", "хурма"]
# for index, fruits in enumerate(fruits):
#     print(f"{index+1}. {fruits}")

# fruits  = ["яблоко", "банан", "хурма", "хурма"]
# for index, fruit in enumerate(fruits, start=1):
#     print(f'{index}. {fruit}')

# person = {'name': 'Иван', 'age': 30, 'city': 'Москва'}
# for value, key in person.items():
#     print(f"{key}: {value}")

# from itertools import product
#
# for x, y in product(range(3), range(2)):
#     print(f'({x}, {y})')

# from itertools import groupby
#
# data = ['a', 'a', 'b', 'c', 'c', 'c', 'b', 'a']
#
# for key, group in groupby(data):
#     print(f'{key}: {list(group)}')
a = 25
c = [ ]
b = []
for i in