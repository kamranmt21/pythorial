import timeit

stmt_1 = "func_1(100)"

setup_1 = """def func_1(x: int) -> list[str]:
    return [str(n) for n in range(x)]"""

stmt_2 = "func_2(100)"

setup_2 = """def func_2(x: int) -> list[str]:
    return list(map(str, range(x)))"""

number = 100000

print(timeit.timeit(stmt=stmt_1,setup=setup_1, number=number))
print(timeit.timeit(stmt=stmt_2,setup=setup_2, number=number))

