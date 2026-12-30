#Task 1 

from typing import Callable


def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci
fib = caching_fibonacci()

print(fib(10))
print(fib(15))


#Task 2

import re
from typing import Callable

def generate_numbers(text: str):
    pattern = r'(?<!\w)\d+\.\d+(?!\w)'
    numbers = re.findall(pattern, text)
    for num in numbers:
        yield float(num)


def sum_profit(text: str, func: Callable):
    return sum(func(text))
text = "20.12 or 20.2and 12.28 . 333. and 2.9 or4.4 and 5.5"

total_income = sum_profit(text, generate_numbers)
print (f"Загальна сума: {total_income}")
