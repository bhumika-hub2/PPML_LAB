n = int(input("Enter a no. :"))
a,b = 0,1

print("Fibonacci series: ",end="")

for i in range(n):
    print(a,end="")
    a,b = b,a+b 