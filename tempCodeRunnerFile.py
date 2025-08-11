lib = ["Harry Potter", "Sherlock Holmes", "Psychology of Money", "C Programming", "Java Computing", 
      "Game of Thrones", "Wings of Fire", "Python Programming", "Data Structure and Algorithm", "Greek Mythology"]

print("Select any operation: \n \t 1. List of books \n \t 2. Borrowing book \n \t 3. Returning book \n \t 4. Exit")

try:
    n = int(input("Enter the option you prefer: "))
except ValueError:
    print("Please enter a valid number for the option.")
    exit()

if n < 1 or n > 4:
    print("Please enter a valid option from 1 to 4.")
elif n == 1:
    print("The books available are:")
    for book in lib:
        print("\t ->", book)
elif n == 2:
    m = input("Enter the book you want to borrow: ")
    found = False
    for book in lib:
        if book.lower() == m.lower():
            found = True
            lib.remove(book)
            print(f"You have borrowed: {book}")
            break
    if not found:
        print("The book you entered is not available in the library.")
elif n == 3:
    o = input("Enter the book you prefer to return: ")
    lib.append(o.capitalize())
    print(f"The book '{o}' has been returned.")
elif n == 4:
    print("You are exiting the library system.")
