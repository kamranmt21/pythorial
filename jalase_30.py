name_list = {'shelf', 'Ali', 'Akbar', 'book', 'jail', 'Asghar', 'Farhad'}

def check_uppercase(x:str):
    return x[0].isupper()


# map
temp1 = list(map(check_uppercase, name_list))
print(temp1)

# filter
temp2 = list(filter(check_uppercase, name_list))
print(temp2)

# lambda
temp3 = list(filter(lambda x: x[0].isupper(), name_list))
print(temp3)

