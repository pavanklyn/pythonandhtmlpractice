class Library:
    def __init__(self):
        self.books = [
            {"title": "The 7 Habits of Highly Effective People", "status": "Available"},
            {"title": "The Alchemist", "status": "Available"},
            {"title": "The Power of Now", "status": "Available"},
            {"title": "To Kill a Mockingbird", "status": "Available"},
            {"title": "The Hitchhiker's Guide to the Galaxy", "status": "Available"},
            {"title": "The Little Prince", "status": "Available"},
            {"title": "Sapiens: A Brief History of Humankind", "status": "Available"},
            {"title": "The Devil in the White City", "status": "Available"},
            {"title": "1984", "status": "Available"},
            {"title": "Rich Dad Poor Dad", "status": "Available"}
        ]

    def display_books(self):
        if not self.books:
            print("Library is empty.")
        else:
            print("\nAvailable Books:")
            for book in self.books:
                print(f" - {book['title']} (Status: {book['status']})")

    def add_book(self, title):
        self.books.append({'title': title, 'status': 'Available'})
        print(f"Book '{title}' added to the library.")

    def borrow_book(self, title):
        for book in self.books:
            if book['title'].lower() == title.lower() and book['status'] == 'Available':
                book['status'] = 'Borrowed'
                print(f"You have borrowed '{title}'.")
                return
        print(f"Book '{title}' is not available or already borrowed.")

    def return_book(self, title):
        for book in self.books:
            if book['title'].lower() == title.lower() and book['status'] == 'Borrowed':
                book['status'] = 'Available'
                print(f"You have returned '{title}'.")
                return
        print(f"Book '{title}' not found in borrowed list.")

# Driver code
library = Library()

while True:
    print("\n--- Library Menu ---")
    print("1. Display Books")
    print("2. Add Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        library.display_books()
    elif choice == '2':
        title = input("Enter book title to add: ")
        library.add_book(title)
    elif choice == '3':
        title = input("Enter book title to borrow: ")
        library.borrow_book(title)
    elif choice == '4':
        title = input("Enter book title to return: ")
        library.return_book(title)
    elif choice == '5':
        print("Exiting the Library System.")
        break
    else:
        print("Invalid choice. Please try again.")
