"""
OOP - Faculty Management System (Q4): accept, display, update, search by phone number.
"""


class Faculty:
    def __init__(self):
        self.name = None
        self.fid = None
        self.phone = None
        self.dept = None

    def update(self):
        self.name = input("Enter Name : ")
        self.fid = input("Enter Faculty ID : ")
        self.phone = input("Enter Phone Number : ")
        self.dept = input("Enter Department : ")

    def display(self):
        print(self.fid, self.name, self.phone, self.dept)


def main():
    faculty_list = []
    while True:
        print("1:Accept, 2:Display, 3:Update, 4:Search by Phone, 5:Exit")
        choice = int(input())
        if choice == 1:
            f = Faculty()
            f.update()
            faculty_list.append(f)
        elif choice == 2:
            for f in faculty_list:
                f.display()
        elif choice == 3:
            fid = input("Enter Faculty ID to update : ")
            for f in faculty_list:
                if f.fid == fid:
                    f.update()
        elif choice == 4:
            phone = input("Enter phone number to search : ")
            for f in faculty_list:
                if f.phone == phone:
                    f.display()
        else:
            break


if __name__ == "__main__":
    main()
