"""
OOP - Book Management System (Q8): accept, display, update, search by author.
"""


class Book:
    def __init__(self):
        self.title = None
        self.author = None
        self.isbn = None
        self.price = None

    def update(self):
        self.title = input("Enter Book Title : ")
        self.author = input("Enter Author Name : ")
        self.isbn = input("Enter ISBN : ")
        self.price = input("Enter Price : ")

    def display(self):
        print(self.isbn, self.title, self.author, self.price)


def main():
    book_list = []
    while True:
        print("1:Accept, 2:Display, 3:Update, 4:Search by Author, 5:Exit")
        choice = int(input())
        if choice == 1:
            b = Book()
            b.update()
            book_list.append(b)
        elif choice == 2:
            for b in book_list:
                b.display()
        elif choice == 3:
            isbn = input("Enter ISBN of book to update : ")
            for b in book_list:
                if b.isbn == isbn:
                    b.update()
        elif choice == 4:
            author = input("Enter author name to search : ")
            for b in book_list:
                if b.author == author:
                    b.display()
        else:
            break


if __name__ == "__main__":
    main()
