def log_calls(func):
    def wrapper(*args, **kwargs):
        print(f"ВЫЗОВ ФУНКЦИИ: {func.__name__}")
        
        result = func(*args, **kwargs)

        print(f"РЕЗУЛЬТАТ: {result}")
        print(f"Функция {func.__name__} завершена\n")

        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

@log_calls
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

add(5, 3)
greet("Даша")
greet("Петр", greeting="Привет")