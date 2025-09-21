# 1) финобачи - список из n чисел (каждое число = сумме 2 предыдущих 2 = 1 + 1, 3 = 1 + 2, 5 = 2 + 3, 8 = 3 + 5)
# 2) сортировка пузырьком (сортированный список)
# 3) решето эратосфена (все простые числа до n)

from typing import Iterable, List

def fibonacci(n: int) -> List[int]:# передаем n int, выход list[int]
    if isinstance(n, bool):
        raise TypeError("n dolshno bit int (not bool)")
    if not isinstance(n, int):
        raise TypeError("dolshno bit int")
    if n < 0:
        raise ValueError("n dolshno bit non-negative")

    if n == 0:
        return []
    if n == 1:
        return [0]

    res = [0,1]
    for i in range(2,n):
        res.append(res[-1] + res[-2])
    return res

def bubble_sort(seq: Iterable[float]) -> List[float]:
    try:
        data = list(seq)
    except TypeError as e:
        raise TypeError("seq dolshno bit be iterable of numbers") from e

    for i in data:
        if isinstance(i, bool) or not isinstance(i, (int, float)):
            raise TypeError("all elements dolshno bit int or float")

    arr = data[:]     # копия
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def resheto_eratosfena(n: int) -> List[int]:
    if isinstance(n, bool):
        raise TypeError("n dolshno bit int (not bool)")
    if not isinstance(n, int):
        raise TypeError("n dolshno bit int")
    if n < 2:
        raise ValueError("n dloshno bit >= 2")

    numbers = list(range(2, n + 1)) # список всех число от 2 до n
    prostie = []
    while numbers:
        p = numbers[0]  # берём первое число — простое
        prostie.append(p)

        # удаляем все числа, которые делятся на p
        for x in numbers[:]:
            if x % p == 0:
                numbers.remove(x)

    return prostie




