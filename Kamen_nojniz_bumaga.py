# import hashlib
# from string import hexdigits
#
#
# def my_hash(text):
#     return hashlib.sha256(text.encode()).hexdigest()
# hash_password = "54b522e8e26130ce07bd9ef1b5d54da96b8feea3df9f855a90c4dbe70f24656a"
# input_password = input("Пароль")
# hash_input_password = my_hash(input_password)
# if hash_password == hash_input_password:
#     print("Здравствуйте")
# else:
#     print("Неверный пароль")


@test.describe("rock paper scissors")import codewars_test as test
from solution import rps

def basic_tests():
    @test.it("Player 1 wins")
    def player_1_wins():
        test.assert_equals(rps('rock', 'scissors'), "Player 1 won!")

    @test.it("Player 2 wins")
    def player_2_wins():
        test.assert_equals(rps('scissors', 'rock'), "Player 2 won!")

    @test.it("Draw ")
    def draw():
        test.assert_equals(rps('rock', 'rock'), 'Draw!')
