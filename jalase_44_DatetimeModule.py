# Datetime Module:

import datetime

# time:

mytime = datetime.time(2,20)
# mytime = datetime.time(2,70)  # ValueError: minute must be in 0..59

print(f'hour:   {mytime.hour}')
print(f'minute: {mytime.minute}')
print(f'second: {mytime.second}')

print(mytime)
print(type(mytime))

###########
print('')

mytime2 = datetime.time(13, 21, 34, 18)

print(f'hour:   {mytime2.hour}')
print(f'minute: {mytime2.minute}')
print(f'second: {mytime2.second}')
print(f'microsecond: {mytime2.microsecond}')

print(mytime2)

########################################
print('')

# date:

mydate = datetime.date(2023, 11, 23)

print(f'year: {mydate.year}')
print(f'month: {mydate.month}')
print(f'day: {mydate.day}')

print(mydate)
print(mydate.ctime())  # ctime format

###########
print('')

todaydate = datetime.date.today()

print(todaydate)
print(f'this year: {todaydate.year}')
print(todaydate.ctime())  # ctime format

########################################
print('')

# datetime:

mydatetime = datetime.datetime(2024, 12, 12, 15, 31, 40, 255)

print(mydatetime)
print(mydatetime.ctime())  # ctime format

############
print('')

mydatetime = mydatetime.replace(year=2025)  # Return a new datetime with new values for the specified fields. this is not a inplace function.

print(mydatetime)
print(mydatetime.ctime())  # ctime format

########################################
print('')

date1 = datetime.date(2025, 11, 20)
date2 = datetime.date(2025, 12, 12)

result = date2 - date1

print(result)
print(type(result))
print(f'days: {result.days}')

########################################
print('')

date1 = datetime.datetime(2023, 11, 12, 12, 21, 18)
date2 = datetime.datetime(2025, 12, 20, 15, 35, 22)

result = date2 - date1

print(result)
print(type(result))
print(f'seconds: {result.seconds}')
print(f'total seconds: {result.total_seconds()}')

########################################
print('')

