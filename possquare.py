while True:
    n = input("Please enter a positive number(0 to exit): ")
    n = int(n)
    if n < 0:
        print("We only allowed positive number. Try again...")
        continue
    if n == 0:
        break
    print("Square of", n, " is", n*n)