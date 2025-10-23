a=[
    (1, "Эконом", 0),
    (2, "Эконом", 1),
    (3, "Эконом", 0),
    (4, "Комфорт", 1),
    (5, "Комфорт", 0),
    (6, "Бизнес", 1),
    (7, "Бизнес", 0),
    (8, "Люкс", 0)
]
count = {}
for i in a:
    tarif = i[1]
    count[tarif] = count.get(tarif, 0) + 1
b = {t: c/len(a) for t, c in count.items()}
print(b)
