year = input("input a year: ")
year = int(year)

if year % 4 != 0:
    print("no")
else:
    if year % 100 != 0:
        print("yes")
    else:
        if year % 400 != 0:
            print("no")
        else:
            print("yes")