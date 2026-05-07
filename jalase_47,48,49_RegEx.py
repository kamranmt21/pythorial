import re

# T: abbrevation of Text
# P: abbrevation of Pattern
# R: abbrevation of Result

T11 = '(123)-456-7890\n(111)-222-3333\n(000)-000-0000'

P11 = r'\(\d{3}\)-\d{3}-\d{4}'

# search function:
R11 = re.search(P11, T11)

print('R11: search function')
print(f'{" "*4}{R11}')
print(f'{" "*4}span:  {R11.span()}')
print(f'{" "*4}start: {R11.start()}')
print(f'{" "*4}end:   {R11.end()}')
print(f'{" "*4}group: {R11.group()}')
# print(R1.group(1))  # this will through "IndexError: no such group"

# findall function:
R12 = re.findall(P11, T11)

print('R12: findall function')
print(f'{" "*4}{R12}')

# finditer function:
R13 = re.finditer(P11, T11)

print('R13: finditer function')
for x in R13:
    print(f'{" "*4}{x}')

############################

# compile function:

T21 = '(123)-456-7890\n(111)-222-3333\n(000)-000-0000'

P21 = re.compile(r'(\(\d{3}\))-(\d{3})-(\d{4})')

R21 = re.search(P21, T21)

print('R21: search function, using compile function')
print(f'{" "*4}{R21}')
print(f'{" "*4}group: {R21.group()}')
print(f'{" "*4}group 1: {R21.group(1)}')
print(f'{" "*4}group 2: {R21.group(2)}')
print(f'{" "*4}group 3: {R21.group(3)}')
# print(f'{" "*4}group 3: {R21.group(4)}')  # this will through "IndexError: no such group"

############################

# OR:

T31 = '(123)-456-7890\n09152223333\n021-12345678\n+982100000000\n+989121231234'

P31 = r'\(\d{3}\)-\d{3}-\d{4}|\d{11}|\d{3}-\d{8}|\+\d{12}'

R31 = re.findall(P31, T31)

print('R31: multiple patterns using OR (|)')
print(f'{" "*4}{R31}')

############################

# some tricks:

T41 = '5 Lorem ipsum'
T42 = 'dolor sit amet 2'
T43 = 'Duis aute irure dolor in reprehenlorderit in'
T44 = ''

P41 = r'^\d.+'
P42 = r'.+\d$'
P43 = r'[\S]*lor[\S]*'

R41 = re.findall(P41, T41)
R42 = re.findall(P42, T42)
R43 = re.findall(P43, T43)

print('R41:')
print(f'{" "*4}{R41}')
print('R42:')
print(f'{" "*4}{R42}')
print('R43:')
print(f'{" "*4}{R43}')

