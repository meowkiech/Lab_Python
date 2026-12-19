def sum_before_13(numbers):
    total = 0
    for number in numbers:
        if number == 13:
            break
        total += number
    return total


if __name__ == "__main__":
    try:
        numbers = list(map(int, input("Введите числа через пробел: ").split()))
        print("Сумма:", sum_before_13(numbers))
    except ValueError:
        print("Ошибка: вводите только целые числа.")
