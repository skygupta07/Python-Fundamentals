try:
    print(10/0)


except ZeroDivisionError:
    print("Can't divide by zero")

finally:
    print("End")
