
def partial(func, *args, **kwargs):
    """Повертає нову функцію з частково застосованими аргументами.
    Аргументи:
        func: Функція, до якої застосовуються аргументи.
        *args: Позиційні аргументи для часткового застосування.
        **kwargs: Іменовані аргументи для часткового застосування.
    """
    def newfunc(*fargs, **fkwargs):
        new_kwargs = kwargs.copy()
        new_kwargs.update(fkwargs)
        return func(*args, *fargs, **new_kwargs)
    return newfunc

# Приклад використання:
def multiply(x, y):
    return x * y
double = partial(multiply, 2)
print(double(5))  # Виведе: 10
def add(x, y, z):
    return x + y + z

add_five = partial(add, 5)
print(add_five(3, 2))  # Виведе: 10
add_ten_and_five = partial(add, z=5)
print(add_ten_and_five(3, 2))  # Виведе: 10