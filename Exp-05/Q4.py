numbers = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    num = int(input("Enter the element: "))
    numbers.append(num)
print("Original list: ",numbers)
numbers = list(set(numbers))
numbers.sort()