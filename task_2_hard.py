import random

def infinite_random_generator():
    while True:
        yield random.randint(1, 100)

my_generator = infinite_random_generator()

print("Нажмите Enter для генерации числа")
print("Введите 'стоп' или 'stop' для выхода")

while True:
    user_input = input()

    if user_input.lower() in ['стоп', 'stop']:
        print("Генератор остановлен")
        break

    print(f"Сгенерировано число: {next(my_generator)}")