"""
OOP - Auto-generated USN / ID using a class (static) variable.
"""


class Student:
    count = 0  # class variable - one copy shared by ALL objects

    def __init__(self):
        self.name = None
        self.usn = None

    def update(self):
        self.name = input("Enter Name : ")
        Student.count = Student.count + 1  # accessed via the class name
        # zero-pad the running count to 3 digits: 001, 002, ...
        self.usn = '4VV24CI' + str(Student.count).zfill(3)

    def display(self):
        print(self.usn, self.name)


# Padding alternatives (Labpgm 2): to format the count as 3 digits
count = 76
print(str(count).zfill(3))                 # 076
print(f"{count:03d}")                      # 076
print(str(count // 100) + str((count % 100) // 10) + str(count % 10))  # 076
