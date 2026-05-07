# package: a set of modules

import mymodule
import mypackage.mainmodule
# from mypackage import mainmodule
import mypackage.subpackage_1.submodule
# from mypackage.subpackage_1 import submodule


mymodule.func_1()

mypackage.mainmodule.main_func()

mypackage.subpackage_1.submodule.sub_function()
print(mypackage.subpackage_1.submodule.main_value)


if __name__ == '__main__':
    print('TRUE')
else:
    print('FALSE')

