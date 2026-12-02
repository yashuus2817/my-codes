# Python program to calculate SGPA and CGPA
def convertgrade(grade):
    if grade == 'F':
        return 0
    elif grade == 'A+':
        return 10
    else:
        return 9 - (ord(grade) - ord('A'))

print("To calculate SGPA and CGPA")
credit = []
c = 0.0

prev_cgpa = float(input("Enter previous CGPA: "))
prev_credits = float(input("Enter credits earned up to previous semester: "))

no_of_sub = int(input("Enter number of subjects (8 or 9): "))
while no_of_sub < 8 or no_of_sub > 9:
    no_of_sub = int(input("Enter number of subjects (8 or 9): "))

grades = ('A+', 'A', 'B', 'C', 'D', 'E', 'F')

for i in range(no_of_sub):
    a = input("Enter grade: ").upper()
    while a not in grades:
        a = input("Invalid grade. Re-enter the grade: ").upper()
    b = int(input("Enter credits: "))
    c = c + convertgrade(a) * b
    credit.append(b)

cre = sum(credit)
d = c / cre
print("Present SGPA:", d)

new_CGPA = (d * cre + prev_cgpa * prev_credits) / (cre + prev_credits)
print("Total CGPA:", new_CGPA)
