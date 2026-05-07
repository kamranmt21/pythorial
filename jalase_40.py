
value_1: int = 123

def func_1(text):
    print(text)

try:
    func_1('Lurem Ipsum!')
except NameError as e:
    print(str(e))

try:
    print(value_1)
except NameError as e:
    print(str(e))

# روش حذف متغییر ها و توابع:
del func_1
del value_1

try:
    func_1('Lurem Ipsum!')
except NameError as e:
    print(str(e))

try:
    print(value_1)
except NameError as e:
    print(str(e))

