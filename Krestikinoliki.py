# board = [""] * 9
# krestik_nolik = ["0", "X", "0", "X", "0", "X", "0", "X", "0"]
# krestnol = 0
#
#
# while True:
#     def trinatripole(board):
#         print(board[0:3])
#         print(board[3:6])
#         print(board[6:9])
#     c = 0
#     for i in range(9):
#         if board[i] == "":
#             c += 1
#
#     if c == 0:
#         print("Game over")
#         break
#
#
#
#
#     a = int(input("На какую клетку идти?"))
#     if board[a] != "":
#         print("На эту клетку нельзя ходить! Выберите другую")
#         a = int(input("На какую клетку идти?"))


    if board[a] == "":
        board[a] = krestik_nolik[krestnol]
    krestnol=krestnol+1
    if board[0]==board[1]==board[2]:
        if board[0] and board[1] and board[2]!="":
            trinatripole(board)
            print("WIN")
            break
    elif board[3]==board[4]==board[5]:
        if board[3] and board[4] and board[5] != "":
            trinatripole(board)
            print("WIN")
            break
    elif board[6]==board[7]==board[8]:
        if board[6] and board[7] and board[8] != "":
            trinatripole(board)
            print("WIN")
            break
    elif board[0]==board[4]==board[8]:
        if board[0] and board[4] and board[8] != "":
            trinatripole(board)
            print("WIN")
            break
    elif board[6]==board[4]==board[2]:
        if board[0] and board[1] and board[2]!="":
            trinatripole(board)
            print("WIN")
            break
    elif board[0]==board[3]==board[6]:
        if board[0] and board[3] and board[6] != "":
            trinatripole(board)
            print("WIN")
            break
    elif board[2]==board[5]==board[8]:
        if board[2] and board[5] and board[8] != "":
            trinatripole(board)
            print("WIN")
            break

    trinatripole(board)    elif board[1]==board[4]==board[7]:
        if board[1] and board[4] and board[7] != "":
            trinatripole(board)
            print("WIN")
            break