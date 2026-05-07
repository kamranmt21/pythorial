#list comprehension

t = "Lurem Ipsum"

#normal list
list_1 = []
for x in t:
	list_1.append(x)
print(list_1)

#list comprehension
list_2 = [x for x in t]
print(list_2)

#list comprehension with if condition
list_3 = [x for x in t if x == 'u']
print(list_3)

#list comprehension with nested for loop
list_4 = [(x*y) for x in [5,6,7] for y in [10,100,1000]]
print(list_4)

#list comprehension with nested for loop with if condition
list_5 = [(x*y) for x in [5,6,7] for y in [10,100,1000] if x >= 6]
print(list_5)

#list comprehension with nested for loop with if-else condition
list_6 = [(x*y) if x >= 6 else 1 for x in [5,6,7] for y in [10,100,1000]]
print(list_6)

