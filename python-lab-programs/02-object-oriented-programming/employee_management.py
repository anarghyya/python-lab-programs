"""
OOP - Employee Management System (Q2): accept, display, update, delete.
"""


class Employee:
    def __init__(self):
        self.name = None
        self.eid = None
        self.salary = None

    def update(self):
        self.name = input("Enter Name : ")
        self.eid = input("Enter Employee ID : ")
        self.salary = input("Enter Salary : ")

    def display(self):
        print(self.eid, self.name, self.salary)


def main():
    emp_list = []
    while True:
        print("1:Accept, 2:Update, 3:Display, 4:Delete, 5:Exit")
        choice = int(input())
        if choice == 1:
            e = Employee()
            e.update()
            emp_list.append(e)
        elif choice == 2:
            eid = input("Enter Employee ID to update : ")
            for e in emp_list:
                if e.eid == eid:
                    e.update()
        elif choice == 3:
            for e in emp_list:
                e.display()
        elif choice == 4:
            eid = input("Enter Employee ID to delete : ")
            for e in emp_list:
                if e.eid == eid:
                    emp_list.remove(e)
                    break  # break right after remove, so the loop does not skip an item
        else:
            break


if __name__ == "__main__":
    main()
