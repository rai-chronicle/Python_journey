#Library Management System
from unittest import case

def listBook():
    with open("book.txt") as f:
        book=f.readlines()
        print(book)
        for ind,book in enumerate(book):
            print(f"{ind+1}. {book}" , end="")


# Add new book
def add_book():
    book_name=input("Enter the name of the book you want to add: ")   
    with open("book.txt", "a") as f:
        f.write(f"\n{book_name}")
        print("!!!Alert!!!\n Book added successfully.")

# Borrow book
def borrow_book():
    book_name=input("Enter the name of the book you want to borrow: ")
    with open("book.txt") as f:
        text=f.read()
        new_text=text.replace(book_name, "Borrowed")
    with open("book.txt", "w") as f:
        f.write(new_text)
        print("!!Alert!!!\nYou have borrowed the book successfully.")
        print("Kindly return the book within 15 days.")

# Return book
def return_book():  
    book_name=input("Enter the name of the book you want to return: ") 
    with open("book.txt", "r") as f:
        text=f.read()
        new_text=text.replace("Borrowed", book_name)
    with open("book.txt", "w") as f:
        f.write(new_text)
        print("!!Alert!!!\nYou have returned the book successfully.")

#Remove book
def remove_book():
    book_name = input("Enter the exact name of the book to remove: ").strip()
    with open("book.txt", "r") as f:
        lines = f.read().splitlines()
    if book_name in lines:
        new_lines = [line for line in lines if line != book_name]
        with open("book.txt", "w") as f:
            f.write("\n".join(new_lines) + "\n")
        print(f"!!Alert!!!\n'{book_name}' has been removed successfully.")
    else:
        print("Error: That book is not in the library.")  
remove_book()

while True:
    print()
    print("\n===Welcome to the Library Management System===")
    ch = int(input("\n1.Add Book\n2.Borrow Book\n3.Return Book\n4.List Books\n5.Remove Book\n6.Exit\nEnter your choice: "))

    if ch==1:
        add_book()
    elif ch==2:
        borrow_book()
    elif ch==3:
        return_book()
    elif ch==4:
        listBook()
    elif ch==5:
        remove_book()
    elif ch==6:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")