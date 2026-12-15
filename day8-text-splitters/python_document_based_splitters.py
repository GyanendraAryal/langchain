from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully.")

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()
            print("-" * 30)

    def search_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student

        return None


def main():
    manager = StudentManager()

    student1 = Student("Ram", 21, "Computer Science")
    student2 = Student("Sita", 22, "Information Technology")

    manager.add_student(student1)
    manager.add_student(student2)

    manager.display_students()

    result = manager.search_student("Ram")

    if result:
        print("Student found:", result.name)
    else:
        print("Student not found.")


if __name__ == "__main__":
    main()
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=400,
    chunk_overlap=40,
)
chunks = splitter.split_text(text)
print(f"{len(chunks)} document's loaded")
for chunk in chunks:
    print("Chunk: ",chunk)
