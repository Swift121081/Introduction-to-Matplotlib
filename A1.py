import matplotlib.pyplot as plt

students_names=["Sanjay","Rahul","Karan","Wasin","Ramesh","Ajay","Sartaj","Praya"]
students_marks=[35,50,20,45,25,40,25,40]

marks_perc = []
for x in students_marks:
    res = (x/50)*100
    marks_perc.append(res)

print(marks_perc)

# line chart
def marks_line_chart():
    plt.plot(students_names,students_marks)
    plt.title("Students Marks Graph")
    plt.xlabel("Studets names")
    plt.ylabel("Students Marks")
    plt.show()

marks_line_chart()

    #bar chart
def percentage_bar_chart():
    plt.bar(students_names,marks_perc)
    plt.title("Students' Percentage Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Studets Percentage")
    plt.show()

percentage_bar_chart()