def log_calls(func):
    """Декоратор для логирования вызовов функции"""
    def wrapper(*args, **kwargs):
        print(f"ВЫЗОВ ФУНКЦИИ: {func.__name__}")
        print(f"Аргументы: {args} {kwargs}")
        
        result = func(*args, **kwargs)

        print(f"РЕЗУЛЬТАТ: {result}")
        print(f"Функция {func.__name__} завершена")
        print("-" * 30)
        
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

@log_calls
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

add(5, 3)
greet("Анна")
greet("Петр", greeting="Привет")