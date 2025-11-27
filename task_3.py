import random

def rand_generator(limit):
    for _ in range(limit):
        yield random.randint(0, 100)

test = rand_generator(5)
print(next(test))

for number in test:
    print(number)