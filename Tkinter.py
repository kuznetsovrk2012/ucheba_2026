# import tkinter as tk
# root = tk.Tk()
#
# entry1 = tk.Entry(root)
# entry2 = tk.Entry(root)
# entry3 = tk.Entry(root)
# entry4 = tk.Entry(root)
# entry5 = tk.Entry(root)
# entry6 = tk.Entry(root)
# entry7 = tk.Entry(root)
# entry8 = tk.Entry(root)
# entry9 = tk.Entry(root)

# entry.pack(side="left")
# entry.pack(side = "left"
# import tkinter as tk
#
# root = tk.Tk()
# root.geometry("400x100")
#
# e1 = tk.Entry(root)
# e2 = tk.Entry(root)
# e3 = tk.Entry(root)
#
# e1.grid(row=0, column=0)
# e2.grid(row=0, column=1)
# e3.grid(row=0, column=2)
#
# root.mainloop()
import tkinter as tk

root = tk.Tk()
root.title("Поле крестики-ноликиgnnfggnffngfgnf")
root.geometry("300x300")
def say_hi():
    print("Привет")

for row in range(3):
    for col in range(3):
        btn = tk.Button(
            root,
            text="",
            width=6,
            height=3,
            tk.Button(root, text="Нажми", command=say_hi),
        )
        btn.grid(row=row, column=col)


root.mainloop()


 