from collections import defaultdict
import random

class Cat:
    counter = 0

    def __init__(self, t):
        Cat.counter += 1
        self.id = Cat.counter
        self.type = t

    def __eq__(self, other):
        if not isinstance(other, Cat):
            return NotImplemented
        return self.id == other.id and self.type == other.type

    def __hash__(self):
        return hash((self.id, self.type))

    def __str__(self):
        return f"Cat#{self.id} ({self.type})"

types_list = [
    "Сіамський", "Перський", "Мейн-кун", "Британський короткошерстний", "Шотландський вислоухий",
    "Сфінкс", "Бенгальський", "Абіссінський", "Український левкой", "Норвезький лісовий",
    "Рагдолл", "Бірманський", "Екзот", "Орієнтальний", "Девон-рекс",
    "Корніш-рекс", "Манчкін", "Саванна", "Тойгер", "Чорний кіт"
]

def make_cats(n):
    cats = []
    for i in range(n):
        t = random.choice(types_list)
        cats.append(Cat(t))
    return cats

def update(cats):
    types = set()
    by_type = defaultdict(list)
    for c in cats:
        types.add(c.type)
        by_type[c.type].append(c)
    return types, by_type

def show(cats, types, by_type):
    print("\n--- cats ---")
    if len(cats) == 0:
        print("пусто")
    else:
        for i in range(len(cats)):
            print(i, cats[i])

    print("\n--- types ---")
    print(types)

    print("\n--- cats_by_types ---")
    for k in by_type:
        print(k, "->", [str(c) for c in by_type[k]])
    print()

print("Фабрика котиків")
while True:
    try:
        n = int(input("Скільки котиків згенерувати? "))
        if n > 0:
            break
    except:
        pass
    print("Введіть число > 0")

cats = make_cats(n)
types, by_type = update(cats)
show(cats, types, by_type)

while True:
    print("1 - видалити")
    print("2 - додати")
    print("3 - показати")
    print("4 - вихід")
    ch = input("вибір: ")

    if ch == "1":
        if len(cats) == 0:
            print("немає котиків")
            continue
        try:
            idx = int(input("індекс: "))
            if 0 <= idx < len(cats):
                print("видалено", cats[idx])
                del cats[idx]
                types, by_type = update(cats)
                show(cats, types, by_type)
            else:
                print("невірний індекс")
        except:
            print("помилка")

    elif ch == "2":
        print("типи:")
        for i in range(len(types_list)):
            print(i + 1, types_list[i])
        try:
            num = int(input("номер типу: "))
            if 1 <= num <= 20:
                new = Cat(types_list[num - 1])
                cats.append(new)
                types, by_type = update(cats)
                print("додано", new)
                show(cats, types, by_type)
            else:
                print("невірний номер")
        except:
            print("помилка")

    elif ch == "3":
        show(cats, types, by_type)

    elif ch == "4":
        break

    else:
        print("невідома команда")