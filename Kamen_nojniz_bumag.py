import random
a = ["камень","ножницы","бумага"]
b = input("Kamen nojniz oder bumaga")


random_a = random.choice(a)

if a == random_a:
    print("ты победил")
elif random_a=="камень" and b == "ножницы":
    print("ты проиграл")
elif random_a == "" and b == ""