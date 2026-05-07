print(hex(262654))
print(bin(262654))
print(oct(262654))

print(f'2**4: {2**4}')
print(f'pow(2,4): {pow(2,4)}')

print(f'abs -10: {abs(-10)} | abs 10: {abs(10)}')

print(f'round 5.3: {round(5.3)}')
print(f'round 5.8: {round(5.8)}')
print(f'round 5.5: {round(5.5)}')
print(f'round 6.5: {round(6.5)}')
print(f'round 7.5: {round(7.5)}')
print(f'round 8.5: {round(8.5)}')

print(f'round 12.736625985 ndigits 3: {round(12.736625985,3)}')

def decimal_to_binary(x: int) -> str:
    l = []
    while x > 0:
        l.append(x % 2)
        x = x // 2
    result = '0b'
    for n in l[::-1]:
        result = result + str(n)
    return result


def decimal_to_hexadecimal(x: int) -> str:
    digits = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
    l = []
    while x > 0:
        index = x % 16
        l.append(digits[index])
        x = x // 16
    result = '0x'
    for n in l[::-1]:
        result = result + str(n)
    return result


print(bin(262654))
print(decimal_to_binary(262654))
print(hex(262654))
print(decimal_to_hexadecimal(262654))

