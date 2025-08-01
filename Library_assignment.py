# Class for Book
class Book:
    def __init__(self, author, title, num_of_pages):
        self.author = author
        self.title = title
        self.num_of_pages = num_of_pages

# Class for Shelf
class Shelf:
    def __init__(self):
        self.books = []
        self.is_shelf_full = False

    def add_book(self, book):
        if len(self.books) < 5:
            self.books.append(book)
            print(f"Book '{book.title}' added to shelf.")
        else:
            print("Shelf is full! Can't add more books.")
        self.is_shelf_full = len(self.books) == 5

    def replace_books(self, pos1, pos2):
        if pos1 <= 0 or pos1 > 5 or pos2 <= 0 or pos2 > 5:
            print("Invalid positions! Must be between 1 and 5.")
            return

        index1 = pos1 - 1
        index2 = pos2 - 1

        if index1 >= len(self.books) or index2 >= len(self.books):
            print("One or both positions are empty. Cannot swap.")
        else:
            self.books[index1], self.books[index2] = self.books[index2], self.books[index1]
            print(f"Swapped books at position {pos1} and {pos2}.")

# Class for Reader
class Reader:
    def __init__(self, reader_id, name):
        self.reader_id = reader_id
        self.name = name
        self.books_read = []

    def read_book(self, title):
        self.books_read.append(title)
        print(f"{self.name} read the book '{title}'.")

# Class for Library
class Library:
    def __init__(self):
        self.shelves = [Shelf(), Shelf(), Shelf()]
        self.readers = []

        # Add 2 predefined books to each shelf
        book1 = Book("Author A", "Book A1", 200)
        book2 = Book("Author B", "Book B1", 150)
        book3 = Book("Author A", "Book A2", 220)
        book4 = Book("Author C", "Book C1", 180)
        book5 = Book("Author B", "Book B2", 190)
        book6 = Book("Author C", "Book C2", 210)

        self.shelves[0].add_book(book1)
        self.shelves[0].add_book(book2)
        self.shelves[1].add_book(book3)
        self.shelves[1].add_book(book4)
        self.shelves[2].add_book(book5)
        self.shelves[2].add_book(book6)

    def is_there_place_for_new_book(self):
        for shelf in self.shelves:
            if not shelf.is_shelf_full:
                return True
        return False

    def add_new_book(self, book):
        for shelf in self.shelves:
            if not shelf.is_shelf_full:
                shelf.add_book(book)
                return
        print("No space available in the library to add a new book.")

    def delete_book(self, title):
        for shelf in self.shelves:
            for book in shelf.books:
                if book.title == title:
                    shelf.books.remove(book)
                    shelf.is_shelf_full = len(shelf.books) == 5
                    print(f"Book '{title}' has been removed from the library.")
                    return
        print(f"Book '{title}' not found in the library.")

    def register_reader(self, name, reader_id):
        new_reader = Reader(reader_id, name)
        self.readers.append(new_reader)
        print(f"Reader '{name}' has been registered.")

    def remove_reader(self, name):
        for reader in self.readers:
            if reader.name == name:
                self.readers.remove(reader)
                print(f"Reader '{name}' has been removed.")
                return
        print(f"No reader named '{name}' found.")

    def search_by_author(self, author):
        result = []
        for shelf in self.shelves:
            for book in shelf.books:
                if book.author == author:
                    result.append(book.title)
        return result

# -------- Main Program --------
def main():
    library = Library()

    while True:
        print("\nLibrary Management System Menu:")
        print("1. Add a book")
        print("2. Delete a book")
        print("3. Register a new reader")
        print("4. Remove a reader")
        print("5. Search books by author")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            author = input("Enter author: ")
            title = input("Enter title: ")
            pages = int(input("Enter number of pages: "))
            new_book = Book(author, title, pages)
            library.add_new_book(new_book)

        elif choice == '2':
            title = input("Enter the title of the book to delete: ")
            library.delete_book(title)

        elif choice == '3':
            name = input("Enter reader's name: ")
            reader_id = int(input("Enter reader ID: "))
            library.register_reader(name, reader_id)

        elif choice == '4':
            name = input("Enter the name of the reader to remove: ")
            library.remove_reader(name)

        elif choice == '5':
            author = input("Enter author's name: ")
            books = library.search_by_author(author)
            if books:
                print("Books by", author + ":")
                for b in books:
                    print("-", b)
            else:
                print("No books found by that author.")

        elif choice == '6':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please choose from 1 to 6.")

# Run the program
if __name__ == "__main__":
    main()
