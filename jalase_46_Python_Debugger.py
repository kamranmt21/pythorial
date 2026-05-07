# Python Debugger

import pdb

a = 2
b = 5
c = 'asghar'

x = a + b

pdb.set_trace()
y = b + c

# (Pdb) print(a)
# 2
# (Pdb) print(b)
# 5
# (Pdb) print(x)
# 7
# (Pdb) print(y)
# *** NameError: name 'y' is not defined

