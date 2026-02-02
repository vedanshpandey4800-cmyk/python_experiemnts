day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    leap = True
else:
    leap = False
if month == 2:
    max_days = 29 if leap else 28
elif month in [1, 3, 5, 7, 8, 10, 12]:
    max_days = 31
else:
    max_days = 30
day += 1
if day > max_days:
    day = 1
    month += 1
    if month > 12:
        month = 1
        year += 1
print("Next Date:")
print("day =", day, "month =", month, "year =", year)
