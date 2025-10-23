a=["male", "student", "yes"]
b=["female", "student", "no"]
def hamming_distance(a, b):
    return sum(x != y for x, y in zip(a, b))
rasst = hamming_distance(a,b)
print(rasst)


