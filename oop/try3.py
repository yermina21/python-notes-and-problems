class Book:

    def __init__(self, title, author):
        if not title:
            raise ValueError("Invalid title")

        if not author:
            raise ValueError("Invalid author")

        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if not self.available:
            raise ValueError("Book is already borrowed")

        self.available = False

    def return_book(self):
        if self.available:
            raise ValueError("Book is already available")

        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"

        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Status: {status}"
        )


def main():
    try:
        title = input("Title: ")
        author = input("Author: ")

        book = Book(title, author)

        while True:
            print("\n1. Borrow Book")
            print("2. Return Book")
            print("3. Show Book")
            print("4. Exit")

            choice = input("Choose: ")

            try:
                if choice == "1":
                    book.borrow()
                    print("Book borrowed successfully")

                elif choice == "2":
                    book.return_book()
                    print("Book returned successfully")

                elif choice == "3":
                    print(book)

                elif choice == "4":
                    break

                else:
                    print("Invalid choice")

            except ValueError as e:
                print(e)

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()