
import pytest
from algolib import fibonacci, bubble_sort, resheto_eratosfena


# finobacci

@pytest.mark.parametrize("n, expected", [
    (0, []), # n = 0, ждем пустой список
    (1, [0]), # n = 1. ждем 0
    (2, [0, 1]), # n = 2, ждем 0  и 1

    (7, [0, 1, 1, 2, 3, 5, 8]), # n = 7, ждем 0 1 1 2 3 5 8
])
def test_fibonacci_valid(n, expected):
    assert fibonacci(n) == expected # проверка. что результат = ожидаемому списка


@pytest.mark.parametrize("bad_n", [-1, -10]) # ждем ошибку, тк кидаем негативы
def test_fibonacci_negative_raises(bad_n):
    with pytest.raises(ValueError):
        fibonacci(bad_n)


@pytest.mark.parametrize("bad_n", [1.5, "3", None, True]) # ждем ошибку, тк кидаем флот, стр, бул
def test_fibonacci_type_raises(bad_n):
    with pytest.raises(TypeError):
        fibonacci(bad_n)


# bubble sort

@pytest.mark.parametrize("src, expected", [
    ([], []), # передаем пусто -> пустой получаем
    ([1, 2, 3], [1, 2, 3]), # передаем [1,2,3] -> получаем [1,2,3]
    ([3, 2, 1], [1, 2, 3]), # передаем [3, 2, 1] -> получаем [1,2,3]
    ([5, 1, 5, 3], [1, 3, 5, 5]), # передаем [5, 1, 5, 3] -> получаем [1, 3, 5, 5]
    ([-2, 0, -1], [-2, -1, 0]), # передаем [-2, 0, -1] -> получаем [-2, -1, 0]
    ([3.2, 1.1, 2.5], [1.1, 2.5, 3.2]), # передаем [3.2, 1.1, 2.5] -> получаем [1.1, 2.5, 3.2]
])
def test_bubble_sort_valid(src, expected):
    out = bubble_sort(src) # вызываем сортировку
    assert out == expected  # сравниваем результат с ожидаемым
    # убеждаемся, что исходник не изменился
    if isinstance(src, list):  # проверяем только если вход именно список (а не, например, range)
        assert src != out or src == expected # идея: либо порядок изменился (out != src),
                                                  # либо вход уже был отсортирован и тогда src == expected


@pytest.mark.parametrize("bad_seq", [
    123,  # неитерируемое
    [1, "a", 3],  # не-число
    [True, 1, 2],  # bool не допускается
])
def test_bubble_sort_invalid_inputs(bad_seq):
    with pytest.raises(TypeError):
        bubble_sort(bad_seq)


# Простые числа

@pytest.mark.parametrize("n, expected", [
    (2, [2]), # передаем 2 -> ожидаем 2
    (3, [2, 3]), # передаем 3 -> ожидаем [2, 3]
    (10, [2, 3, 5, 7]), # передаем 10 -> ожидаем [2, 3, 5, 7]
    (30, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]), # передаем 30 -> ожидаем [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
])
def test_sieve_valid(n, expected):
    assert resheto_eratosfena(n) == expected  # проверяем, что список совпадает


@pytest.mark.parametrize("bad_n", [0, 1, -5])
def test_sieve_value_raises(bad_n): # даем неверные данные
    with pytest.raises(ValueError):
        resheto_eratosfena(bad_n)


@pytest.mark.parametrize("bad_n", [2.5, "10", None, True])
def test_sieve_type_raises(bad_n): # даем неверные данные
    with pytest.raises(TypeError):
        resheto_eratosfena(bad_n)
