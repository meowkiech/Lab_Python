import numpy as np


def shuffle_numbers(numbers):
    return np.random.permutation(numbers).tolist()


if __name__ == "__main__":
    try:
        numbers = list(map(int, input("Введите числа через пробел: ").split()))
        print("Исходный список:", numbers)
        print("Перемешанный список:", shuffle_numbers(numbers))
    except ValueError:
        print("Ошибка: вводите только целые числа.")
