
# xod  = int(input("Куда вы хотите сходить?"))
# a = ["|", "|", "|",
#      "|","|","|",
#      "|","|","|",]
#
#
#
# xods = []
# xods.append(xod)
#
# a[xod] = "0"
# print(a)
# print(xods)
a = ["|", "|", "|",
     "|", "|", "|",
     "|", "|", "|"]

xods = []
find_pustota = []
while True:
    xod = int(input("Куда вы хотите сходить? "))


    krestic_or_nolik = input("Крестик или нолик")
    if krestic_or_nolik == "0":
        a[xod] = "0"
    else:
        a[xod] = "X"

    # Добавляем ход в список
    xods.append(xod)

    # Обновляем поле


    # Выводим текущее состояние
    print("Поле:", a)
    print("Все ходы:", xods)
    for i in a:
        if i == "|":
            find_pustota.append(i)
            if len(find_pustota) == 0:
                break

