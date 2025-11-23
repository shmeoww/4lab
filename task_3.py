import random

def rand_generator(limit):
    for _ in range(limit):
        yield random.randint(0, 100)

# Использование в цикле for
print("Все числа из генератора:")
for number in rand_generator(5):
    print(number)