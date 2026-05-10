def product(*numbers):
    result = 1

    for number in numbers:
        result *= number

    return result


print(product(2, 3))
print(product(2, 3, 4))
print(product(1, 2, 3, 4, 5))