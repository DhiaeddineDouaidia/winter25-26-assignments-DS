class Student:
    def __init__(self, name, student_id, courses_and_grades):
        self.name = name
        self.student_id = student_id

        
        if isinstance(courses_and_grades, list) or isinstance(courses_and_grades, tuple):
            self.courses_and_grades = {course: grade for course, grade in courses_and_grades}
        else:
            self.courses_and_grades = courses_and_grades

    
    def get_average_grade(self):
        grades = self.courses_and_grades.values()
        return sum(grades) / len(grades)

    
    def add_course_and_grade(self, course_name, grade):
        self.courses_and_grades[course_name] = grade

    
    def get_honors_courses(self, threshold=90):
        honors = []
        for course, grade in self.courses_and_grades.items():
            if grade >= threshold:
                honors.append(course)
        return honors

    
    def get_unique_grades(self):
        return set(self.courses_and_grades.values())

#part 2
all_students = []


s1 = Student("Alice", "1001", {"Math": 85, "Science": 92, "History": 78})


s2 = Student("Bob", "1002", {"English": 75, "Biology": 82, "Chemistry": 79})

s3 = Student("Charlie", "1003", [("Art", 95), ("PE", 88)])

all_students.extend([s1, s2, s3])


for student in all_students:
    avg = student.get_average_grade()

    if avg > 80:
        honors = student.get_honors_courses()
        print(f"{student.name} has an excellent average of {avg:.2f} and the following honor courses: {honors}")
    else:
        student.add_course_and_grade("Study Skills", 100)
        print(f"{student.name} had an average of {avg:.2f}, so 'Study Skills' with grade 100 was added.")


for student in all_students:
    print(f"{student.name}'s unique grades: {student.get_unique_grades()}")