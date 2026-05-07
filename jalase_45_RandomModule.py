# Random Module:

import random

print(f'randint 0, 100: {random.randint(0, 100)}')
print(f'random: {random.random()}')

print('')

random.seed(101)

print(f'randint 0, 100 with seed 101: {random.randint(0, 100)}')
print(f'randint 0, 100 with seed 101: {random.randint(0, 100)}')
print(f'randint 0, 100 with seed 101: {random.randint(0, 100)}')

random.seed(None)  # will use NO seed

print('')

mylist1 = [1,2,3,4,5,6,10,12,33,50,96,42]

print(f'random choice from list: {random.choice(mylist1)}')
print(f'5 random choices from list: {random.choices(population=mylist1, k=5)}')
print(f'5 random choices from list without repetition: {random.sample(population=mylist1, k=5)}')

print('')

print(f'original mylist: {mylist1}')
random.shuffle(mylist1)
print(f'shuffled mylist: {mylist1}')

print('')

print(f'random float between 0 and 100: {random.uniform(0, 100)}')  # this function will return a float between a and b

print('')

