p = float(input('Enter priciple amount: '))
r = float(input('Enter rate of interest: '))
t = float(input('Enter time: '))
si = (p*r*t)/100
a = p*(1+r/100)
ci = a+p
print('Simple Interest= ',si)
print('Compound Interest= ',ci)