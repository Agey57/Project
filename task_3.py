class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if course in self.courses_attached and course in student.courses_in_progress:
            student.grades.setdefault(course, []).append(grade)
        else:
            return "Ошибка"


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 0 <= grade <= 10
        ):
            lecturer.grades.setdefault(course, []).append(grade)
        else:
            return "Ошибка"


# Создание экземпляров
student1 = Student("Иван", "Иванов", "м")
student2 = Student("Мария", "Петрова", "ж")

lecturer1 = Lecturer("Петр", "Петров")
lecturer2 = Lecturer("Ольга", "Сидорова")

reviewer1 = Reviewer("Алексей", "Смирнов")
reviewer2 = Reviewer("Елена", "Кузнецова")

# Пример данных
student1.courses_in_progress += ["Python", "Java"]
student1.finished_courses += ["Введение в программирование"]

student2.courses_in_progress += ["Python"]
student2.finished_courses += ["Git"]

lecturer1.courses_attached += ["Python"]
lecturer1.grades = {"Python": [9, 8, 10]}

lecturer2.courses_attached += ["Java"]
lecturer2.grades = {"Java": [7, 9, 8]}

reviewer1.courses_attached += ["Python"]
reviewer2.courses_attached += ["Java"]

# Вызовы методов
student1.rate_lecture(lecturer1, "Python", 9)
reviewer1.rate_hw(student1, "Python", 10)


# Функция подсчёта средней оценки студентов по курсу
def average_student_grade(students, course):
    total = 0
    count = 0
    for student in students:
        if course in student.grades:
            grades = student.grades[course]
            total += sum(grades)
            count += len(grades)
    return total / count if count > 0 else 0


# Функция подсчёта средней оценки лекторов по курсу
def average_lecturer_grade(lecturers, course):
    total = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades = lecturer.grades[course]
            total += sum(grades)
            count += len(grades)
    return total / count if count > 0 else 0


students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(average_student_grade(students, "Python"))  # Средняя оценка студентов по Python
print(average_lecturer_grade(lecturers, "Python"))  # Средняя оценка лекторов по Python
