import numpy as np


def get_saati_value():
    '''
    ввод значения по шкале саати
    '''
    while True:

        val = input("Введите значение по шкале Саати: ").strip()
        try:
            if "/" in val:
                parts = val.split("/")
                if len(parts) != 2:
                    raise ValueError

                num = float(parts[0])
                den = float(parts[1])
                if den == 0:
                    raise ValueError
                return num / den
            else:
                v = float(val)
                if v <= 0:
                    raise ValueError
                return v

        except:
            print("Ошибка ввода. Примеры: 3  или  1/5")


def create_pairwise_matrix(n, names, title):
    '''
    Создание мпс
    :param n: инты, кол-во элементов
    :param names: список строк; название элементов
    :param title: строка; название матрицы
    '''
    print("Матрица попарных сравнений:", title)

    matrix = np.ones((n, n))

    for i in range(n):
        for j in range(i + 1, n):
            print(f"\nНасколько '{names[i]}' важнее '{names[j]}' ?")

            val = get_saati_value()
            matrix[i][j] = val
            matrix[j][i] = 1 / val
    print("\nМатрица:")
    print(matrix)
    return matrix


def normalize_matrix(matrix):
    '''
    нормализация матрицы
    :param matrix: исходная мпс
    :return: нормализованную м-цу
    '''
    col_sum = matrix.sum(axis=0)
    norm_matrix = matrix / col_sum
    weights = norm_matrix.mean(axis=1)
    return norm_matrix, weights


def main():
    print("Метод анализа иерархий (AHP)")
    print("Задача: выбор университета")
    print("Шкала Саати (шкала важности/приоритета):\n1  - одинаково"
          "\n3  - немного важнее\n5  - значительно важнее\n7  - сильно важнее"
          "\n9  - абсолютно важнее\nесли наоборот -> вводите 1/3 , 1/5 и тд")

    # ввод альтернатив
    n_alt = int(input("\nВведите количество университетов (>=3): "))
    alternatives = []

    for i in range(n_alt):
        name = input(f"Название университета {i + 1}: ")
        alternatives.append(name)

    # ввод критериев
    n_crit = int(input("\nВведите количество критериев (>=5): "))
    criteria = []

    for i in range(n_crit):
        name = input(f"Название критерия {i + 1}: ")
        criteria.append(name)

    # матрица критериев
    C = create_pairwise_matrix(n_crit, criteria, "Критерии")
    norm_C, weights_C = normalize_matrix(C)

    print("\nНормализованная матрица критериев:")
    print(norm_C)

    print("\nВектор весов критериев:")
    print(weights_C)

    # матрицы альтернатив
    alt_weight_vectors = []

    for i in range(n_crit):
        A = create_pairwise_matrix(
            n_alt,
            alternatives,
            f"Альтернативы по критерию '{criteria[i]}'"
        )

        norm_A, weights_A = normalize_matrix(A)
        print("\nНормализованная матрица:")
        print(norm_A)

        print("\nВектор приоритетов альтернатив:")
        print(weights_A)
        alt_weight_vectors.append(weights_A)

    # матрица альтернатив
    alt_matrix = np.column_stack(alt_weight_vectors)
    print("Матрица альтернатив")
    print(alt_matrix)

    # умножение на веса критериев
    global_priorities = alt_matrix @ weights_C
    print("Глобальные приоритеты")

    for i in range(n_alt):
        print(alternatives[i], ":", round(global_priorities[i], 4))

    # решение
    best_index = np.argmax(global_priorities)
    print("Лучший университет:")
    print(alternatives[best_index])


# запуск программы
if __name__ == "__main__":
    main()


