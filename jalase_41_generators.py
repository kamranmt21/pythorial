# Generators:

# defenition:
def power_two(x: int):
    for i in range(x):
        yield 2**i


# usage:
variable_1 = power_two(10)

print(power_two(10))

for i in power_two(10):
    print(i, end=' ')
else:
    print('')

print(list(power_two(10)))

print(next(power_two(10)))

#####################################

# defenition:
def fibo(x: int):
    a = 1
    b = 1
    temp = 1
    for i in range(x):
        yield a
        temp = a
        a = b
        b = b + temp
        # a, b = b, a + b  # second procedure


# usage:
print(fibo(10))

for i in fibo(10):
    print(i, end=' ')
else:
    print('')

print(list(fibo(10)))

print(next(fibo(10)))

#####################################

# usage:
text = "Lurem Ipsum"

iter_text = iter(text)

print(iter_text)

for i in iter_text:
    print(i, end=' ')
else:
    print('')

# print(list(iter_text))  # this will work as well

# print(next(iter_text))  # this will work as well

