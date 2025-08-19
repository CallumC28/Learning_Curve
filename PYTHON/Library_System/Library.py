import csv
import os

class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

class Library:
    def __init__(self):
        self.books = []
        self.load_books_from_csv()

    def load_books_from_csv(self):
        # Specify the full path to the Books.csv file
        csv_file = os.path.join(os.path.dirname(__file__), 'Books.csv')
        try:
            with open(csv_file, newline='') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)  # Skip the header row
                self.books = [Book(title, author, available == 'True') for title, author, available in reader]
        except FileNotFoundError:
            print("Books.csv not found. Starting with an empty library.")

    def save_books_to_csv(self):
        csv_file = os.path.join(os.path.dirname(__file__), 'Books.csv')
        with open(csv_file, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Title', 'Author', 'Available'])
            for book in self.books:
                writer.writerow([book.title, book.author, 'True' if book.available else 'False'])

    def add_book_to_csv(self, title, author):
        csv_file = os.path.join(os.path.dirname(__file__), 'Books.csv')
        with open(csv_file, 'a', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([title, author, 'True'])

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        self.add_book_to_csv(title, author)
        print(f"Book '{title}' by {author} added to the library.")

    def display_books(self):
        print("Books available in the library:")
        for book in self.books:
            print(f"{book.title} by {book.author} - {'Available' if book.available else 'Not available'}")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book and book.available:
            book.available = False
            self.save_books_to_csv()
            print(f"You have borrowed '{book.title}' by {book.author}.")
        else:
            print("Book not available or not found.")

    def return_book(self, title):
        book = self.find_book(title)
        if book and not book.available:
            book.available = True
            self.save_books_to_csv()
            print(f"You have returned '{book.title}' by {book.author}.")
        else:
            print("Book not found or already available.")

# Main function
def main():
    library = Library()

    while True:
        print("\n1. Display Books")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Add Book (Librarian)")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            library.display_books()
        elif choice == '2':
            title = input("Enter the title of the book you want to borrow: ")
            library.borrow_book(title)
        elif choice == '3':
            title = input("Enter the title of the book you want to return: ")
            library.return_book(title)
        elif choice == '4':
            title = input("Enter the title of the book you want to add: ")
            author = input("Enter the author of the book: ")
            library.add_book(title, author)
        elif choice == '5':
            print("Thank you for using the library. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
