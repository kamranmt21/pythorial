# Math Module:

import math

x = 5.41

print(f'ceil:  {math.ceil(x)}')
print(f'floor: {math.floor(x)}')
print(f'round: {round(x)}')

# در تابع round برای جلوگیری از ایجاد خطای فاحش در محاسبات، اعداد با مقدار اعشار 0.5 یکی در میان رو بالا یا رو به پایین رند می شوند.
# به این سورت که اعداد با عدد صحیح زوج رو به پایین رند می شوند، و اعداد با عدد صحیح فرد رو به بالا رند می شوند.
print(f'round on 4.5: {round(4.5)}')  # result: 4
print(f'round on 5.5: {round(5.5)}')  # result: 6
print(f'round on 6.5: {round(6.5)}')  # result: 6
print(f'round on 7.5: {round(7.5)}')  # result: 8

print('')

print(f'pi:  {math.pi}')
print(f'e:   {math.e}')
print(f'inf: {math.inf}')
print(f'nan: {math.nan}')

print('')

print(f'log 2:  {math.log(2)}')
print(f'log 10: {math.log(10)}')
print(f'log e:  {math.log(math.e)}')
print(f'log 100 in base of 10: {math.log(100, 10)}')
print(f'log 100 in base of 10: {math.log10(100)}')

print('')

print(f'sin 90: {math.sin(90)}')
print(f'cos 90: {math.cos(90)}')
print(f'tan 90: {math.tan(90)}')

print('')

