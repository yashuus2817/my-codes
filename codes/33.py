# Data Visualization using Matplotlib
# Each graph is a separate program: 7(a) to 7(e).

#7(a) Bar Graph
import matplotlib.pyplot as plt

subjects = ['Python', 'Java', 'C', 'HTML']
marks = [85, 75, 90, 80]

plt.bar(subjects, marks)
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.title('Student Marks')
plt.show()

#7(b) Pie Chart
import matplotlib.pyplot as plt

subjects = ['Python', 'Java', 'C', 'HTML']
marks = [85, 75, 90, 80]

plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title('Student Marks')
plt.show()

#7(c) Box Plot
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.boxplot(marks)
plt.title('Marks Box Plot')
plt.ylabel('Marks')
plt.show()

#7(d) Histogram
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(marks, bins=5)
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.title('Marks Histogram')
plt.show()

#7(e) Scatter Plot
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6]
marks = [35, 40, 50, 60, 70, 85]

plt.scatter(hours, marks)
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.title('Study Hours vs Marks')
plt.show()
