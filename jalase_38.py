print('Welcome to the script!\n')

try:
    x = int(input('Enter a number: '))
    y = int(input('Enter another number: '))
except TypeError as e:
    print('TypeError occured! ' + str(e))
except ValueError as e:
    print('ValueError occured! ' + str(e))
except Exception as e:
    print('Error occured! ' + str(e))
else:
    sum = x + y
    print(sum)
finally:
    print('Job Done!')

