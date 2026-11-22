class Student:
    college_name="abc"
    def __init__(self,name,cgpa):
        self.name=name
        self.cgpa=cgpa

   

stud1=Student("utkarsh",9.1)

print(stud1.name,stud1.cgpa)
print(Student.college_name)

