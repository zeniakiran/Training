# School Class Organiser
# Python 3 standard library only

# PART 1: Create a list of students
student_list = ["Aiden", "Paula", "Ricky", "Sonia", "Dan"]
print("Students in class:", student_list)

# PART 2: Access information from the list
print("Number of students:", len(student_list))
print("First student:", student_list[0], "| Last student:", student_list[-1])
print("First three students:", student_list[:3])


# PART 3: Remove a student from the list
def delete_student(names, student):
    """Remove a student if their name exists in the list."""
    if student in names:
        names.remove(student)
        return True
    return False


student_list.append("Maria")

leaving_student = input("Enter the name of the student leaving: ")
print("Student removed:", delete_student(student_list, leaving_student))

print("Remove Kevin:", delete_student(student_list, "Kevin"))

# Arrange student names alphabetically
student_list.sort()
print("Alphabetical class list:", student_list)


# PART 4: Create a dictionary containing teacher details
teacher_info = {
    "name": "Mr. Smith",
    "subject": "Python",
    "experience": 5
}

print("\nTeacher details:", teacher_info)


# PART 5: Access and modify dictionary values
print("Teaching subject:", teacher_info["subject"])
print("Email address:", teacher_info.get("email", "Not found"))

teacher_info["experience"] = 6
teacher_info["room"] = "Lab 2"

teacher_info.pop("experience")

print("Teacher information after changes:", teacher_info)


# PART 6: Connect roll numbers with student names
roll_list = [1, 2, 3, 4, 5]
student_directory = dict(zip(roll_list, student_list))

print("\nStudent directory:", student_directory)


# PART 7: Search for a student using their roll number
def search_student(records, roll_number):
    """Find a student using their roll number."""
    return records.get(roll_number, "No student found with this roll number")


search_roll = int(input("Enter a roll number to search: "))
print(f"Student at roll number {search_roll}:", search_student(student_directory, search_roll))

print("Roll number 9:", search_student(student_directory, 9))


# PART 8: Check an empty list
vacant_class = []

print("Empty class information:", len(vacant_class), vacant_class[:3],
      delete_student(vacant_class, "Dan"))