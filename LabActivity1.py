def check_borrowing(overdue_books, status):
    if overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"
        
successful_borrowers = 0
        
while True:
    student_name_input = input("Enter your name ('exit' to stop ): ").strip()
    
    if student_name_input == "exit":
        break
    
    overdue_input = input("How much time is left on your break? (yes/no): ").strip().lower()
    status_input = input ("Status? (active/suspended): ").lower()
    books = int(input("How many books they want to borrow?: "))
    
    result = check_borrowing(overdue_input, status_input)
    
    if result == "Not allowed: overdue books":
        print (student_name_input + ", Not allowed: overdue books")
    elif result == "Not allowed: suspended account":
        print (student_name_input + ", Not allowed: suspended account")
    elif books <=0 :
        print("Must borrow at least 1 book.")
    elif books >3 :
        print("Only 3 books allowed to borrow.")
    else:
        print("Borrowing allowed")
        successful_borrowers += 1


    print()
    
print(f"Total successful borrowers: {successful_borrowers}")
