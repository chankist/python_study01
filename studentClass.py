class Student:
    hakbun = "20261201" # 클래스 변수

    #생성자 (초기화자)
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade

    #학생 정보를 출력하는 메서드
    def show_info(self):
        print(f"학생 이름 : {self.name}")
        print(f"학생 나이 : {self.age}")
        print(f"학생 학년 : {self.grade}")

class StudentChild(Student):
    def __init__(self,name,age,grade, department, score):
        #부모클래스에게 매개 변수 전달
        super().__init__(name, age, grade)
        self.department = department
        self.score = score

    def show_child_info(self):
        print(f"학과 : {self.department}")
        print(f"입학 점수 : {self.score}")

stu1 = Student("홍길동", 17, 3)
stu1.show_info()

stu2 = Student("김유신", 23, 2)
stu2.show_info()

Student.hakbun
stu1.hakbun
stu2.hakbun

stuChild1 = StudentChild("이순신", 18,3,"컴공과", 85)
stuChild1.show_info()
stuChild1.show_child_info()

stuChild1.hakbun