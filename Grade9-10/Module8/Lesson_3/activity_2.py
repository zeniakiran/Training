    # Student Class - Activity 2
# Python 3 standard library only


# PART 1: Create the Student class
class Student:
    school = "Sunrise School"

    # Method to introduce a student
    def introduction(self):
        """Return a short introduction about the student."""
        return "Hello, I study at " + self.school

    # Method to display student information
    def show_details(self):
        return f"My name is {self.name} and I am in grade {self.grade}."


# PART 2: Create the first student object
student1 = Student()

student1.name = input("Enter student name: ")
student1.grade = int(input("Enter student grade: "))

print(student1.introduction())
print(student1.show_details())

# Calling the method using the class name
print(Student.show_details(student1))


# PART 3: Create another student object
student2 = Student()

student2.name = "Ryan"
student2.grade = 9

print(student2.show_details())