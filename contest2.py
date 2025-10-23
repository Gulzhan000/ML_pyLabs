import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    # Если все нули
    if '1' not in s:
        print("Alice")
        continue

    # Если всех единиц ≤ k, Алиса сразу уберет их
    if s.count('1') <= k:
        print("Alice")
        continue

    # Собираем все подстроки длиной k
    substrings = set(s[i:i+k] for i in range(n-k+1))

    # Если все подстроки одинаковые (например только "111..1" или только "000..0")
    if len(substrings) == 1:
        print("Bob")
    else:
        print("Alice")








