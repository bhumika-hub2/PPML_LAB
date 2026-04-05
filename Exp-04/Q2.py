num = int(input("Enter a no.: "))

if num <= 1:
    print(f"{num} is not a prime number")
else:
    for i in range(2,num):
        if num % i == 0:
            print(num," is not prime no.")
        else:
            print(num," is a prime no.")