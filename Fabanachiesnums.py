num1 = int(input("Введите первое число"))
num2 = [0] * 2
str_otvet = ""
for i in range(0, len(num2)):
    num2[i] = int(input("Введите второе число"))

for x in num2:
    print(x * num1)

for k in num2:
    str_otvet += str(k)
print(num1 * int(str_otvet))
