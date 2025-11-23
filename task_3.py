import random

def rand_generator(limit):
    for _ in range(limit):
        yield random.randint(0, 100)

for number in rand_generator(5):
    print(number)