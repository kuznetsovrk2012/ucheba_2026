# a = "itproger,football"
# print(a.split(','))


# a = "itproger,football"
# print(a.split(','))

# a = "itproger,football"
# hobby = a.split(",")
#
# for i in range(len(hobby)):
#     hobby[i] = hobby[i].capitalize()
# result = ",".join(hobby)
# print(result)

# word = "Football"
# print(word[4:-1])
data = []
value = 8


def solution():
    import random
    for i in range(5):
        result = "".join(str(random.randint(0, 9)) for _ in range(value))  # Закрыта скобка
        print(result)
        data.append(result)

    print(data)

    # Замена '5' на '6' во всех строках
    for index in range(len(data)):
        if "5" in data[index]:
            data[index] = data[index].replace("5", "6")

    # Запись в файл один раз, после всех обработок
    with open("test.txt", "w") as file:
        file.write("\n".join(data))


if __name__ == "__main__":
    solution()

