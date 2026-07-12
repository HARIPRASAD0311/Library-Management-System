import database

def main():
    # Ensure the database and tables are set up
    database.initialize_db()
    
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Borrow Book")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            database.add_book(title, author)
            print(f"'{title}' added successfully!")
            
        elif choice == "2":
            books = database.get_all_books()
            if not books:
                print("\nNo books in the library yet.")
            else:
                print("\nID  | Title | Author | Status")
                print("-" * 40)
                for book in books:
                    status = "Borrowed" if book[3] == 1 else "Available"
                    print(f"{book[0]} | {book[1]} | {book[2]} | [{status}]")
                    
        elif choice == "3":
            try:
                book_id = int(input("Enter the ID of the book to borrow: "))
                message = database.borrow_book(book_id)
                print(message)
            except ValueError:
                print("Please enter a valid numeric ID.")
                
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()