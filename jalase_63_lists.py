list_1 = [1,2,3,4]

print(list_1)

list_1.append(5)

print(list_1)

list_1.append([6,7])

print(list_1)

list_1.extend([6,7])

print(list_1)

print(list_1.count(5))

print(list_1.index(5))

# print(list_1.index(10))  # will throw an error

list_1.insert(2, 'Hello World!')

print(list_1)

list_1.remove('Hello World!')

print(list_1)

x = list_1.pop()  # will return last member and remove it from list
print(x)
print(list_1)

x = list_1.pop(1)  # will return member in given index and remove it from list
print(x)
print(list_1)

list_2 = [1,2,3,4,5,3]

list_2.remove(3)

print(list_2)

list_2.reverse()

print(list_2)

list_2.sort()

print(list_2)

