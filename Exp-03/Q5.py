marks = []
for i in range(1,6):
    m = int(input(f"Enter marks for {i}:"))
    marks.append(m)
total = sum(marks)
p = (total/250)*100
print("Percentage = ",p)
if 90 <= p <= 100:
    print("Grade = O")
elif 80 <= p <= 90:
    print("Grade = E")
elif 70 <= p <= 80:
    print("Grade = A")
elif 60 <= p <= 70:
    print("Grade = B")
else:
    print("Grade = Fail") 