def main():
    data = input().split()
    if len(data) == 1:
        # Если введено одно число, используем его для всех четырех типов
        a1 = a2 = a3 = a4 = int(data[0])
    else:
        a1, a2, a3, a4 = map(int, data)

    # Простое решение: берем минимум из четырех чисел
    L = min(a1, a2, a3, a4)
    print(L)


if __name__ == "__main__":
    main()






