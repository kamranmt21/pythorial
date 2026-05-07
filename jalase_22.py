from random import shuffle


for i in range(1, 11, 2):
	print(i)

print("*******")

R = range(1, 11, 2)

print(type(R))
print(R)
print(list(R))

print("*******")

text = "Lurem Ipsum"
for i, x in enumerate(text):
	print(i, x)

print("*******")

Z = zip(R,text)

print(type(Z))
print(Z)
print(list(Z))

print("*******")

list_L1 = [22,40,11,96,5,15]

print(list_L1)
print(min(list_L1))
print(max(list_L1))
list_L1.sort()
print(list_L1)
shuffle(list_L1)
print(list_L1)

print("*******")

in_1 = input("Enter your text:")
print(in_1)

print("*******")
