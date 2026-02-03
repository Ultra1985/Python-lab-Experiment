year =int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(" This Year is Leap Year.")
else:
    print(" This Year is Not a Leap Year.")
