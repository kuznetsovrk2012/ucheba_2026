import os

filename = input("Введите имя файла: ")

try:
    # Автоматически находим путь к Рабочему столу
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", filename)
    with open(desktop_path, 'r', encoding='utf-8') as file:
        content = file.read()
        print("Содержимое файла:")
        print(content)

except FileNotFoundError:
    print(f"Файл '{filename}' не найден на Рабочем столе!")