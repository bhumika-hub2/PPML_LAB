#function to check if a number is prime or not
def is_prime(num):
    if num <= 1:
        return "Not a prime number."
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return "Not a prime number."
    return "Prime number."
number = int(input("Enter a number: "))
prime_result = is_prime(number)