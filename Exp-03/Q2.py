a = float(input("Enter 1st value: "))
b = float(input("Enter 2nd value: "))
c = float(input("Enter 3rd value: "))
d = b**2 - 4*a*c

if d > 0:
    root1 = (-b + d**0.5)/(2*a)
    root2 = (-b - d**0.5)/(2*a)
elif d == 0:
    root = -b/(2*a)
    print("One real root: ",root)
else:
    print("No real roots.")