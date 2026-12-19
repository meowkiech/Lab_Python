def greater_than(numbers, x):
    for number in numbers:
        if number > x:
            yield number


if __name__ == "__main__":
    try:
        numbers = list(map(int, input("Введите числа через пробел: ").split()))
        x = int(input("Введите x: "))
        print("Числа больше x:")
        for number in greater_than(numbers, x):
            print(number)
    except ValueError:
        print("Ошибка: вводите только целые числа.")
