import random

variant = ["камень", "ножницы", "бумага"]
# queston = input("Камень ножницы или бумага")

data = {
    ("камень", "камень"): 0,
    ("камень", "бумага"): 1,
    ("камень", "ножницы"): -1,

    ("ножницы", "камень"): 1,
    ("ножницы", "бумага"): -1,
    ("ножницы", "ножницы"): 0,
    ("бумага", "камень"): -1,
    ("бумага", "бумага"): 0,
    ("бумага", "ножницы"): 1,

}

count_ = [0, 0]

while True:
    try:
        queston1 = input("Камень ножницы или бумага (перв.)")
        queston2 = input("Камень ножницы или бумага (втор.)")

        print('Yes' if queston1 in variant else 'No')

        if queston1 not in variant:
            raise ValueError("Только камень ножницы или бумага ")
        if queston2 not in variant:
            raise ValueError("Только камень ножницы или бумага")
    except ValueError as e:
        print(f"Ошибка", {e})


    out = (queston1, queston2)
    # print(data[out])
    if data[out] == 0:
        print('No win')
        continue

    if data[out] == -1:
        count_[1] += +1
    else:
        count_[0] += 1

    print(count_)