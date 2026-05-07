def func_1():
	return 'abc', 100


x = func_1()

print(x)

#ظاهرا برگردوندن مقادیر، بدون پرانتز هم جوابه.. خودش تاپل بر میگردونه.

#############################################

price_list = [('apple', 20), ('strawberry', 50), ('orange', 30), ('mango', 90), ('banana', 80)]

def find_max_price(prices:list[tuple[str,int]]) -> tuple[str,int]:  #tuple unpacking
	max_fruit:str = ''
	max_price:int = 0
	for fruit, price in prices:
		if price > max_price:
			max_price = price
			max_fruit = fruit
	return max_fruit, max_price  #return multiple values

temp1, temp2 = find_max_price(price_list)

print(temp1, temp2)
