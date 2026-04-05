num = int(input("Enter a number: "))

orinum = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if orinum == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

print(rev)