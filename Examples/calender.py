import calendar

year = int(input("Enter year: "))
month = int(input("Enter month: "))
calendar.setfirstweekday(calendar.SUNDAY)
mycal = calendar.month(year, month)
print(mycal)


def isleap(year):
    return None
