dic_1 = {'k1': 1, 'k2': 2}

print(dic_1)

dic_1['k3'] = 3

print(dic_1)

dic_2 = {x:x**2 for x in range(10)}

print(dic_2)

dic_3 = {k:v**2 for k, v in zip(['a','b','c','d','e','f'],range(6))}
print(dic_3)

print(dic_3.items())
print(dic_3.keys())
print(dic_3.values())

