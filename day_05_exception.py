number = input("Enter a number: ")

try:
    number = int(number)
    result = 100 / number
    print(result)

except ValueError:
    print("Invalid number")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Operation successful")

finally:
    print("Execution completed")