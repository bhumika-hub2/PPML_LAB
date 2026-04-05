a = 0
b = 1
sum_even = 0
print("Fibonacci series between 0 and 100: ")

for a in range(100):
    if a > 100:
        break
    print(a,end="")
    if a % 2 == 0:
        sum_even += a
    
    a = b
    b = a+b
    print("\n\n Sum of even values terms : ",sum_even)