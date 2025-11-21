#MAIN FUNCTION
def load_books(filename):
    with open(filename, "r") as file:
        books = file.readlines()

    print("=====================================")
    print("\tPERSONAL LIBRARY TRACKER v1.0")
    print("=====================================")

    if len(books) < 1:
        print("No existing file found.\nStarting with an empty library.")
        return books
    else:
        print("Loading saved books...")
        print(f"\nFile found! {len(books)} books loaded successfully.")
        return books
def add_book():
    book_title = input("Enter book title: ")
    book_author = input("Enter book author: ")
    book_year = int(input("Enter book year: "))
    book_genre = input("Enter book genre: ")
    return Book(book_title, book_author, book_year, book_genre)
def display_library(books):
    if len(books) < 1:
        print("Your library is empty. Add books first!")
        input("Press ENTER to return to main menu...")
    else:
        print("\n================ LIBRARY BOOKS ================")
        for book in books:
            print(f"ID: {book["id"]}\nTitle: {book["title"]}\nAuthor: "
                  f"{book["author"]}\nYear: {book["year"]}\nGenre: {book["genre"]}")
            print("----------------------------------------------\n")

        input("Press ENTER to return to main menu...")

#HELPER
def display_menu():
    print("================= MAIN MENU =================")
    print("1. Add New Book")
    print("2. View All Book")
    print("3. Search Book")
    print("4. Save Library to File")
    print("5. Load Book from File")
    print("6. Exit Program")
def get_input():
    try:
        x = int(input("Choose an option (1-6): "))
        if x < 1 or x > 6:
            print("ERROR: Please enter a number between 1 and 6.\n")
        else:
            print("\n")
            return x
    except ValueError:
        print("ERROR: Please enter a number between 1 and 6.\n")

#CLASSES
class Book:
    def __init__(self, title, author, year, genre):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    def add(self, books, filename):
        id_key = len(books) + 1
        books.append({"id": id_key, "title": self.title, "author": self.author, "year": self.year, "genre": self.genre})
        with open (filename, "a") as file:
           file.write(f"{id_key}. title: {self.title}\tauthor: {self.author}\tyear: {self.year}\tgenre: {self.genre}\n")
        print("Book added successfully!")

#START
with open("library.txt", "a") as f:
    pass

library = load_books("library.txt")
input("\nPress ENTER to continue...")

while True:
    display_menu()
    choice = get_input()

    if choice == 1:
        new_book = add_book()
        new_book.add(library, "library.txt")

    elif choice == 2:
        display_library(library)


