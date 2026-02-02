b = int(input("Enter a year: "))
if (b % 400 == 0) or (b % 4 == 0 and b % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
