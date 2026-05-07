# input validation

x = ''

while True:
    if x.isdigit():
        if  0 <= int(x) <= 10:
            break
    x = input('Enter a number (0-10): ')

num_list = [1,2,3,4,5]

if int(x) in num_list:
    print('is inside range')

