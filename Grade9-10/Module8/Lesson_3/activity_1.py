# Student Class Activity
# Python 3 standard library only


# PART 1: Create a Student class
class Student:

    # This message runs only once when Python reads the class
    print("Student class has been created.")

    # Shared class variables
    school = "Sunrise School"
    grade = 10

    print("Current class grade:", grade)


# PART 2: Create two student objects
student1 = Student()
student2 = Student()

print("Type of student1:", type(student1))


# PART 3: Access and update class variables
print("Student 1 school:", student1.school, "| Student 2 grade:", student2.grade)

updated_grade = int(input("Enter the new class grade: "))

Student.grade = updated_grade

print("Grade after update: Student 1:", student1.grade,
      "| Student 2:", student2.grade)


# PART 4: Give one object its own grade
student1.grade = 12

print("Student 1 grade:", student1.grade,
      "| Student 2 grade:", student2.grade,
      "| Class grade:", Student.grade)