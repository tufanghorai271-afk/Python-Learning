from functools import reduce

numbers = [10, 50, 20, 80, 30]

maximum = reduce(lambda a, b: a if a > b else b, numbers)

print("Maximum =", maximum)