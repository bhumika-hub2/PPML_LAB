#Function to find the factorial of a number
def find_factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers."
    elif num == 0 or num == 1:
        return 1
    else:
        factorial = 1
        for i in range(2, num + 1):
            factorial *= i
        return factorial
number = int(input("Enter a number: "))
factorial_result = find_factorial(number)