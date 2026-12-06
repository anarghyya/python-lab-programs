"""
OOP - Vehicle Management System (Q6): accept, display, update, search by owner.
"""


class Vehicle:
    def __init__(self):
        self.vehicle_no = None
        self.owner = None
        self.model = None

    def update(self):
        self.vehicle_no = input("Enter Vehicle Number : ")
        self.owner = input("Enter Owner Name : ")
        self.model = input("Enter Model : ")

    def display(self):
        print(self.vehicle_no, self.owner, self.model)


def main():
    vehicle_list = []
    while True:
        print("1:Accept, 2:Display, 3:Update, 4:Search by Owner, 5:Exit")
        choice = int(input())
        if choice == 1:
            v = Vehicle()
            v.update()
            vehicle_list.append(v)
        elif choice == 2:
            for v in vehicle_list:
                v.display()
        elif choice == 3:
            vno = input("Enter Vehicle Number to update : ")
            for v in vehicle_list:
                if v.vehicle_no == vno:
                    v.update()
        elif choice == 4:
            owner = input("Enter owner name to search : ")
            for v in vehicle_list:
                if v.owner == owner:
                    v.display()
        else:
            break


if __name__ == "__main__":
    main()
