lib = ["Harry Potter","Sherlock holmes","Psychology of Money","C programming","Java computing","Game of thrones","Wings of fire","Python Programming","Data Structure and algorithm","Greek Mythology"]

print("Select any operation : \n \t 1.List of books \n \t 2.Borrowing book \n \t 3.Returning book \n \t 4.Exit")

n = int(input("Enter the option you prefer : "))

if n < 0:
    print("Enter any other valid options")

elif n < 5:
    for i in range(1,n+1):
        if n==1:
            print("The books available are :")
            for book in lib:
                print("\t ->",book)
        elif n==2:
            m = input("Enter the book you want to borrow : ")
            found = False
            for book in lib:
                if book.lower() == m.lower():
                    found = True
            if found == True:
                for j in range(len(lib)):
                    if lib[j].lower() == m.lower():
                        print("Borrowed book : ",lib.pop(j))
                        break

            else:
                print("The book you entered is not in this library")

        elif n==3:
            o = input("Enter the book you prefer to return : ")
            lib.append(o.capitalize())
            print("The book has been returned : ",lib)

        elif n==4 :
            print("You are exiting the library system")
            for k in range(0,1000):
                pass
                break

        else:
            print("invalid input")