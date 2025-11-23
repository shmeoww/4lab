from functools import reduce
numbers = [1,2,3,4,5]

def sum_reduce(numbers):
    return reduce(lambda x, y: x + y, numbers)

print(sum_reduce(numbers))