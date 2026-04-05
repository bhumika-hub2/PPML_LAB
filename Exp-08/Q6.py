list1 = []
m = int(input("Enter the starting no. for range:"))
n = int(input("Enter the starting no. for range:"))
for i in range(m,n):
    list1.append(i)
print(list1)
sum,count,l,s = 0,0,0,0
for i in range(m,n):
    if i % 3 != 0:
        sum = sum + i
        count = count + 1
        if i > l:
            l = i
        elif i < s:
            s = i
avg = sum / count
print("The sum , average , largest and smallest in the list not divisible by 3 are :",sum,avg,l,s)