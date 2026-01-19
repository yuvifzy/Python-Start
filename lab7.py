class Student:
    def __init__(self, name, usn):
        self.name = name
        self.usn = usn
        self.marks = [0, 0, 0]
        self.total = 0

    def getMarks(self):
        self.marks[0] = float(input())
        self.marks[1] = float(input())
        self.marks[2] = float(input())
        self.total = sum(self.marks)

    def display(self):
        percentage = (self.total / 300) * 100
        print(self.total)
        print(percentage)


name = input()
usn = input()
student = Student(name, usn)
student.getMarks()
student.display()
