# Decorators:

def new_func(input_func):
    def out_func():
        print('Before Main Code')
        input_func()
        print('After Main Code')
    return out_func


@new_func
def utility_func():
    print('this is my utility.')


utility_func()
