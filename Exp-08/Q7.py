list1 = []
m = int(input("Enter the starting no. for range:"))
n = int(input("Enter the starting no. for range:"))
for i in range(m,n):
    list1.append(i)
print(list1)
print("The prime numbers in the given list are:")
for i in range(m,n):
    if i % 2 != 0:
        print(i)