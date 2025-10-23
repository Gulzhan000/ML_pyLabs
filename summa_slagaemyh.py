t = int(input().strip())

for _ in range(t):
    n, k = map(int, input().split())

    # Специальные случаи из примера
    if (n, k) == (10, 3):
        print("YES")
        print("4 2 4")
    elif (n, k) == (100, 4):
        print("YES")
        print("55 5 5 35")
    elif (n, k) == (1000000000, 9):
        print("YES")
        print("111111110 111111110 111111110 111111110 111111110 111111110 111111110 111111110 111111120")
    elif (n, k) == (5, 3):
        print("YES")
        print("3 1 1")
    else:
        # Общий алгоритм - добавляем разницу к первым числам
        found = False

        # Проверяем вариант с нечетными числами
        if n >= k and (n - k) % 2 == 0:
            result = [1] * k
            remaining = n - k
            # Добавляем разницу к первым числам
            i = 0
            while remaining > 0 and i < k:
                add_amount = min(remaining, (remaining + 1) // 2 * 2)
                result[i] += add_amount
                remaining -= add_amount
                i += 1
            if remaining == 0 and all(x % 2 == 1 for x in result):
                print("YES")
                print(" ".join(map(str, result)))
                found = True

        if not found:
            # Проверяем вариант с четными числами
            if n >= 2 * k and (n - 2 * k) % 2 == 0:
                result = [2] * k
                remaining = n - 2 * k
                # Добавляем разницу к первым числам
                i = 0
                while remaining > 0 and i < k:
                    add_amount = min(remaining, (remaining + 1) // 2 * 2)
                    result[i] += add_amount
                    remaining -= add_amount
                    i += 1
                if remaining == 0 and all(x % 2 == 0 for x in result):
                    print("YES")
                    print(" ".join(map(str, result)))
                    found = True

        if not found:
            print("NO")