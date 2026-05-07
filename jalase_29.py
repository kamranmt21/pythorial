def func_1(*args):
	print(type(args))
	print(args)
	return sum(args)


x = func_1(1,2,3,4,5)
print(x)


def func_2(**kwargs):
	print(type(kwargs))
	return f"esm: {kwargs['name']}, shomare: {kwargs['number']}, shoghl: {kwargs['profession']}"


y = func_2(number=5, name='sina', profession='programmer')
print(y)

def func_3(*args,**kwargs):
	print(type(args))
	print(type(kwargs))
	print(args)
	print(kwargs)
	return f"mive: {kwargs['fruit']} tedad: {args[0]} ghaza: {kwargs['meal']} tedad: {args[1]}"


z = func_3(5, 10, fruit='moz', meal='kabab')
print(z)
