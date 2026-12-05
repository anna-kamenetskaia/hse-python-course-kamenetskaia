"""
Задача 5 (base). Таблица оценок.

Таблица — список списков: строки — студенты, столбцы — оценки.

5.1. Верните плоский список всех оценок (вложенный for).
5.2. Верните сумму всех оценок.
5.3. Верните максимальную оценку.
5.4. Верните количество оценок, равных 5.
5.5. Верните список средних оценок по каждому студенту.
"""


def flat(grades):
    return [grade for row in grades for grade in row]



def total(grades):
    return sum(g for row in grades for g in row)


def maximum(grades):
    return max(g for row in grades for g in row)



def count_fives(grades):
    return sum(1 for row in grades for g in row if g == 5)



def averages(grades):
    return [sum(row) / len(row) for row in grades]


if __name__ == "__main__":
    grades = [[5, 4, 5], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 4, 5, 3, 3, 4, 5, 5, 5]
    assert total(grades) == 39
    assert maximum(grades) == 5
    assert count_fives(grades) == 5
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    print("task5 (base): все тесты пройдены.")
