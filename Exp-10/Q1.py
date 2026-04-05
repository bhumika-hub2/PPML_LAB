class employee:
    def  __init__(self, empid, name, basic_pay):
        self.empid = empid
        self.name = name
        self.basic_pay = basic_pay
        self.ta = 0
        self.da = 0
        self.gross_pay = 0
    
    def disp(self):
        print("Employee ID:", self.empid)
        print("Name:", self.name)
        print("Basic Pay:", self.basic_pay)
        print("TA:", self.ta)
        print("DA:", self.da)
        print("Gross Pay:", self.gross_pay)
    
    
    def calc(self):
        self.ta = 0.1 * self.basic_pay
        self.da = 0.4 * self.basic_pay
        self.gross_pay = self.basic_pay + self.ta + self.da
        
empid = input("Enter Employee ID: ")
name = input("Enter Employee Name: ")
basic_pay = float(input("Enter Basic Pay: "))

e1 = employee(empid, name, basic_pay)

e1.calc()

e1.disp()