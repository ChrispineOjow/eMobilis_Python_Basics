# Define a class
class Student:

    # define a constructor
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def display(self):
        print(f"Name:{self.name} Score:{self.score}")


    # define a method to check if student passed
    def pass_mark(self):
        if self.score<=40:
            print(f"Student has failed")
        else:
            print(f"Student has passed ")

student_name=input("Enter your name:")
student_score=int(input("Enter your score:"))
StudentGrade = Student(student_name,student_score)
StudentGrade.display()
StudentGrade.pass_mark()

