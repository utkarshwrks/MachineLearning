class Student:
    def __init__(self,name,cgpa):
        self.name=name
        self.cgpa=cgpa

    def getcgpa(self):
        return self.cgpa

stud1=Student("utkarsh",9.1)

print(stud1.name,stud1.cgpa)
print(stud1.getcgpa())

