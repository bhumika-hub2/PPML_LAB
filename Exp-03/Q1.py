s = input("Enter a string: ")
rev = s[::-1]
if s == rev:
    print("The string is a palindrome.")
else:
    print("The string isn't a palindrome.")