class Student:
    def __init__(self, name, age, major):
        self.name = name
        self.age = age
        self.major = major

def main():
    student1 = Student("Anna", 20, "Computer Science")
    student2 = Student("Jan", 22, "Economics")
    student3 = Student("Kasia", 21, "Data Science")

    for student in [student1, student2, student3]:
        print(f"Name: {student.name}, Age: {student.age}, Major: {student.major}")

if __name__ == "__main__":
    main()