students = ["Manish","Ganesh","Ayush","Anush"]
marks = [40,34,22,67]

pass_mark_list = [mark for mark in marks if mark > 40]
print(pass_mark_list)

grades = {student: ("A" if mark >= 60 else
                  "B" if mark >= 40 else
                  "C" if mark >= 20 else
                  "F")
        for student, mark in zip(students,marks)}
print(grades.items())
unique_grade = {grade for grade in grades.values()}

print(unique_grade)


squares_marks = (mark ** 2 for mark in marks)
tuple_marks = tuple(squares_marks)
print(tuple_marks)