#تبدیل یک تابع به صورت inplace (shuffle) به یک تابع با return
from random import shuffle


num_list = [1,2,3,4,5,6,7,8]

def custom_shuffle(temp_list:list) -> list:
    shuffle(temp_list)
    return temp_list

new_list = custom_shuffle(num_list)
print(new_list)
