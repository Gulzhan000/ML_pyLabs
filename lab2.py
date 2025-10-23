passengers = [
    (1, "Эконом", 0),
    (2, "Эконом", 1),
    (3, "Эконом", 0),
    (4, "Комфорт", 1),
    (5, "Комфорт", 0),
    (6, "Бизнес", 1),
    (7, "Бизнес", 0),
    (8, "Люкс", 0)
]

total = len(passengers)
p_econom = sum(1 for p in passengers if p[1] == "Эконом") / total
p_comfort = sum(1 for p in passengers if p[1] == "Комфорт") / total
p_business = sum(1 for p in passengers if p[1] == "Бизнес") / total
p_lux = sum(1 for p in passengers if p[1] == "Люкс") / total

print(p_econom, p_comfort, p_business, p_lux)




