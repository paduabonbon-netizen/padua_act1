class Student:
    def __init__(self, name, student_id, grade):
        self.__name = name
        self.__student_id = student_id
        self.__grade = grade

    
    def get_name(self):
        return self.__name

    def get_student_id(self):
        return self.__student_id

    def get_grade(self):
        return self.__grade

    
    def set_grade(self, grade):
        self.__grade = grade

    
    def display_info(self):
        print(f"Name: {self.__name} | ID: {self.__student_id} | Grade: {self.__grade}")


# Create two Student objects
student1 = Student("Juan Dela Cruz", "2026-001", 85.0)
student2 = Student("Maria Santos", "2026-002", 88.5)


student1.set_grade(92.0)


student1.display_info()
student2.display_info()