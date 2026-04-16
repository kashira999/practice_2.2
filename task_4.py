import json
import xml.etree.ElementTree as ET
import os

def crypt(data, key=42):
    result = bytearray()
    for b in data:
        result.append(b ^ key)
    return bytes(result)

def upload():
    name = input("Введите имя файла (.json или .xml): ")

    if not os.path.exists(name):
        print("Файл не найден!")
        return

    if name.endswith('.json'):
        try:
            with open(name, 'r', encoding='utf-8') as f:
                json.load(f)
            with open(name, 'r', encoding='utf-8') as f:
                data = f.read()
            enc = crypt(data.encode())
            new_name = name.replace('.json', '.bin')
            with open(new_name, 'wb') as f:
                f.write(enc)
            print(f"Готово! Создан файл: {new_name}")
        except:
            print("Ошибка: неверный JSON файл")

    elif name.endswith('.xml'):
        try:
            ET.parse(name)
            with open(name, 'r', encoding='utf-8') as f:
                data = f.read()
            enc = crypt(data.encode())
            new_name = name.replace('.xml', '.bin')
            with open(new_name, 'wb') as f:
                f.write(enc)
            print(f"Готово! Создан файл: {new_name}")
        except:
            print("Ошибка: неверный XML файл")
    else:
        print("Нужен файл .json или .xml")

def download():
    files = [f for f in os.listdir('.') if f.endswith('.bin')]

    if not files:
        print("Нет .bin файлов")
        return

    print("\nДоступные файлы:")
    for i, f in enumerate(files, 1):
        print(f"{i}. {f}")

    try:
        choice = int(input("Выберите номер: "))
        name = files[choice - 1]

        with open(name, 'rb') as f:
            data = f.read()

        dec = crypt(data)
        new_name = name.replace('.bin', '_расшифровано.txt')
        with open(new_name, 'wb') as f:
            f.write(dec)

        print(f"Готово! Создан файл: {new_name}")
    except:
        print("Ошибка выбора")

def main():
    while True:
        print("\n" + "=" * 40)
        print("1 - Загрузить JSON/XML (создать .bin)")
        print("2 - Скачать .bin (расшифровать)")
        print("3 - Выйти")
        print("=" * 40)

        choice = input("Выбери: ")

        if choice == '1':
            upload()
        elif choice == '2':
            download()
        elif choice == '3':
            print("Пока!")
            break
        else:
            print("Неверно, выбери 1, 2 или 3")


if __name__ == "__main__":
    main()