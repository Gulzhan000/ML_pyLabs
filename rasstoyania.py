import math
def evclid(a, b):
    return math.sqrt(sum((x - y)**2 for x, y in zip(a, b)))
def manhatten(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))
def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))







