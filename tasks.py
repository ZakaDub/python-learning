# 1


def count_calls(func):
    count = 0
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"{func.__name__} вызвана {count} раз(а)")
        return func(*args, **kwargs)
    return wrapper

            


@count_calls
def greet(name):
    print(f"Привет, {name}")
greet("A")
greet("B")
greet("C")
# greet вызвана 1 раз(а)
# greet вызвана 2 раз(а)
# greet вызвана 3 раз(а)

# 2

def double_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result * 2
    return wrapper

@double_result
def add(a, b):
    return a + b
print(add(3, 4))


def to_upper_result(func):
    def wrapper():
        return func().upper()
    return wrapper

@to_upper_result
def get_name():
    return "zakhar"
print(get_name())   # ZAKHAR

# 3


def track(func):
    count = 0
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        result = func(*args, **kwargs)
        print(f"{func.__name__} -> вызов №{count}, результат: {result}")
        return result
    return wrapper


@track

def add(a, b):
    return a + b
print(add(2, 3))   # add → вызов №1, результат: 5
print(add(4, 1))   # add → вызов №2, результат: 5