def count_matches(first, second):
    # Сравниваем соседние пары на одинаковых позициях.
    pairs = zip(zip(first, first[1:]), zip(second, second[1:]))
    return sum(pair1 == pair2 for pair1, pair2 in pairs)


if __name__ == "__main__":
    first = input("Первая строка: ")
    second = input("Вторая строка: ")
    print("Количество совпадений:", count_matches(first, second))
