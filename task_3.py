import json
import urllib.request
import os

FILE = "save.json"

def get_rates():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    data = urllib.request.urlopen(url).read()
    return json.loads(data)['Valute']

def load():
    if os.path.exists(FILE):
        with open(FILE, 'r') as f:
            return json.load(f)
    return {}

def save(groups):
    with open(FILE, 'w') as f:
        json.dump(groups, f)

def show_all(rates):
    print("\nВСЕ ВАЛЮТЫ:")
    for code, info in rates.items():
        print(f"{code}: {info['Value']:.2f} руб.")

def show_one(rates, code):
    code = code.upper()
    if code in rates:
        print(f"{code}: {rates[code]['Value']:.2f} руб.")
    else:
        print("Валюта не найдена!")

def main():
    rates = get_rates()
    groups = load()

    while True:
        print("\n" + "=" * 40)
        print("1 - Все валюты")
        print("2 - Найти валюту")
        print("3 - Мои группы")
        print("4 - Создать группу")
        print("5 - Добавить валюту в группу")
        print("6 - Удалить валюту из группы")
        print("7 - Выйти")
        print("=" * 40)

        choice = input("Выберите: ")

        if choice == '1':
            show_all(rates)

        elif choice == '2':
            code = input("Введите код валюты (USD, EUR и т.д.): ")
            show_one(rates, code)

        elif choice == '3':
            if groups:
                for name, currencies in groups.items():
                    print(f"\n{name}: {', '.join(currencies)}")
            else:
                print("Нет групп")

        elif choice == '4':
            name = input("Название группы: ")
            if name not in groups:
                groups[name] = []
                save(groups)
                print("Группа создана!")
            else:
                print("Уже есть")

        elif choice == '5':
            name = input("Введите название группы: ")
            if name in groups:
                code = input("Код валюты: ").upper()
                if code in rates:
                    groups[name].append(code)
                    save(groups)
                    print("Добавлено!")
                else:
                    print("Нет такой валюты")
            else:
                print("Нет такой группы")

        elif choice == '6':
            name = input("Название группы: ")
            if name in groups:
                print(f"Валюты: {', '.join(groups[name])}")
                code = input("Какую валюту удалить? ").upper()
                if code in groups[name]:
                    groups[name].remove(code)
                    save(groups)
                    print("Удалено!")
                else:
                    print("Нет такой валюты")
            else:
                print("Нет такой группы")

        elif choice == '7':
            print("До свидания!")
            break

        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    main()