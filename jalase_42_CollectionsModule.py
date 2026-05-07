# Collections Module:

import collections

# Counter:

text = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.'

print(text)
print(len(text))

countertext = collections.Counter(text)

print(countertext)
print(countertext.most_common())
print(countertext.most_common(2))

print('################################################')

mylist = ['Asghar' , 'HP', 'Lenovo', 1, 5, 'Lenovo', 'Lenovo', 'bracket', 5, 5, 5, 1399]

counterlist = collections.Counter(mylist)

print(counterlist)

print('################################################')

# defaultdict:

c = {'Fati': 5, 'Zari': 3, 'Nazi': 9}

print(c['Fati'])
# print(c['Aghdas'])  # this line will throw KeyError

d = collections.defaultdict(lambda : 0)

d['Akbar'] = 5
d['Farhad'] = 15
d['Vahid'] = 2

print(d['Farhad'])
print(d['Cracious'])  # this line will NOT throw KeyError

print('################################################')

# namedtuple:

dog = collections.namedtuple('dog', ['Age', 'Brid', 'Color', 'Name'])

Jesi = dog(Age=4, Brid='German Shepherd', Color='black', Name='Jesi')
# Jesi = dog(4, 'German Shepherd', 'black', 'Jesi')  # this will work, also.

print(type(Jesi))
print(Jesi[1])
print(Jesi.Color)

print('################################################')

