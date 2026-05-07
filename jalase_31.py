# Nested Statements and Scope

"""
Scopes:
- Local
- Enclosing function local
- Global (module)
- Build-in (Python)
"""

name = 'Mischelle'  # Global
number = '515'  # Global

def func_1():
    global name
    name = 'Ali'  # Global
    number = '123'  # Local

    def func_2():
        print('hello ' + name + ' ' + number)  # name: Global, number: Enclosing function local
    
    func_2()


func_1()

print('name is: ' + name + ' number ' + number)

