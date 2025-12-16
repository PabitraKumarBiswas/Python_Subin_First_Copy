year = input("input a yar: ")
year = int(year)

if year % 4 ==0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Yes")
else: 
    print("NO")