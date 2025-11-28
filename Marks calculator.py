n = int(input("Enter any  subject there are:"))
marks = []
for i in range(n):
    m = int(input("Enter number of marks students scored:"))
    marks.append(m)
print("The marks in given subjects are:", marks)

total = sum(marks)
print(total)

average = total/n
print(average)

if average > 90 and average < 100:
    print("A+")
elif average > 80 and average < 90:
    print("A")
elif average > 60 and average < 80:
    print("B+")
elif average > 50 and average < 60:
    print("B")
elif average > 40 and average < 50:
    print("C+")
elif average > 30 and average < 40:
    print("C")
else:
    print("Fail")
