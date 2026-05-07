myset = set()

myset.add(1)
myset.add(2)
myset.add(3)

print(myset)
# output: {1, 2, 3}

myset.add(2)  # adding repeated members will not throw errors

print(myset)
# output: {1, 2, 3}

myset.clear()

print(myset)
# output: set()

mylist = [1,1,1,1,2,2,2,3,3,4,5]

myset = set(mylist)

print(myset)
# output: {1, 2, 3, 4, 5}

myset_2 = myset.copy()  # will copy the value, not the pointer.

print(myset_2)
# output: {1, 2, 3, 4, 5}

myset.add(9)

print(myset)
# output: {1, 2, 3, 4, 5, 9}
print(myset_2)
# output: {1, 2, 3, 4, 5}

print(myset.intersection(myset_2))  # اشتراک
# output: {1, 2, 3, 4, 5}

# myset.intersection_update(myset_2)

print(myset.difference(myset_2))
# output: {9}

myset.difference_update(myset_2)  # Remove all elements of another set from this set.

print(myset)
# output: {9}
print(myset_2)
# output: {1, 2, 3, 4, 5}

myset_2.discard(2)
print(myset_2)
# output: {1, 3, 4, 5}

myset_2.discard(10)  # discard will not throw an error if element is not exist. 
print(myset_2)
# output: {1, 3, 4, 5}

print(myset.issubset(myset_2))
# output: False

print(myset.issuperset(myset_2))
# output: False

print(myset.union(myset_2))  # اجتماع
# output: {1, 3, 4, 5, 9}

print(myset.symmetric_difference(myset_2))  # تفاوت هر دو رو با هم نشون میده. هم تفاوت اولی با دومی هم تفاوت دومی با اولی.
# output: {1, 3, 4, 5, 9}

myset.update(myset_2)
print(myset)
# output: {1, 3, 4, 5, 9}

