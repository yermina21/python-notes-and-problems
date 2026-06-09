
class Book:
    def __init__(self, title, author):
        if not title:
            raise ValueError
        if not author:
            raise ValueError
        self.title = title
        self.author = author
        self.availiable = False

    def borrow_book(self):
        if not self.availiable:
            self.availiable = True
            print("Book borrowed successfully")
        else:
            print("Book is already borrowed")
        
    def show_book(self):
      print(f"Title: {self.title}\nAuthor: {self.author}\nStatus: Available")

    def return_book(self):
        if self.availiable:
            self.availiable = False
            print("Book returned successfully")
        else:
            print("Book already returned successfully")
        
def main():

    title = input("title: ")
    author = input("author: ")
    b = Book(title, author)

    while True:
        print("\n1. Borrow Book")
        print("2. Return Book")
        print("3. Show Book")
        print("4. Exit")

        choice = int(input("Choice: "))

        try:
            
                if choice == 1:
                    b.borrow_book()
                elif choice ==2:
                    b.return_book()
                elif choice == 3:
                    b.show_book()
                elif choice == 4:
                    ...
                else:
                    print("invalid choice")

        except ValueError as e:
            print(e)

    
    



if __name__ == "__main__":
    main()