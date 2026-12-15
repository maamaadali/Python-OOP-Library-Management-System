import datetime
from datetime import date

class Book:
    def __init__(self, title, author, isbn, category):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.status = "Available"  # پیش فرض میزاریم ببینیم میتونیم امانت بدیم با نه

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Category: {self.category}, Status: {self.status}"

class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []  # List of borrowed books

    def borrow_book(self, book, due_date):
        self.borrowed_books.append({"book": book, "due_date": due_date})

    def return_book(self, isbn):
        for item in self.borrowed_books:
            if item["book"].isbn == isbn:
                self.borrowed_books.remove(item)
                return True
        return False

    def get_overdue_books(self):
        today = date.today()
        overdue = []
        for item in self.borrowed_books:
            if item["due_date"] < today:
                overdue.append(item)
        return overdue

    def __str__(self):
        return f"Member Name: {self.name}, Member ID: {self.member_id}"

class Librarian:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        return self.username == username and self.password == password

class LibrarySystem:
    def __init__(self):
        self.books = []
        self.members = []
        self.current_user = None #کاربری که وارد میشه اطلاعات رو ذخیره میکنه
        self.is_librarian = False # یه پرچم که میگه اگه کابر عضوه غلط و در غیر این حال درست میده
        # Create a default librarian for testing
        self.librarian = Librarian("admin", "admin123")

    def add_book(self, title, author, isbn, category):
        # Check for duplicate ISBN
        for book in self.books:
            if book.isbn == isbn:
                print("A book with this ISBN already exists!")
                return False
                
        new_book = Book(title, author, isbn, category)
        self.books.append(new_book)        
        print("Book added successfully.")
        return True

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.status == "Borrowed":
                    print("This book is currently borrowed and cannot be removed!")
                    return False
                self.books.remove(book)
                print("Book removed successfully.")
                return True
        print("No book found with this ISBN!")
        return False
        
    def add_member(self, name, member_id):
        # Check for duplicate member ID
        for member in self.members:
            if member.member_id == member_id:
                print("A member with this ID already exists!")
                return False
                
        new_member = Member(name, member_id)
        self.members.append(new_member)
        print("New member registered successfully.")
        return True
        
    def remove_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                if member.borrowed_books:
                    print("This member has borrowed books and cannot be removed!")
                    return False
                self.members.remove(member)
                print("Member removed successfully.")
                return True
        print("No member found with this ID!")
        return False
        
    def search_books(self, keyword):
        found_books = []
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                found_books.append(book) #کلمه کیلیدی (این ) کمک میکنه اگه بخشی از اسم جستجو شد نتیجه بده
        return found_books

    def borrow_book(self, member_id, isbn):
        # Find member
        member = None
        for m in self.members:
            if m.member_id == member_id:
                member = m
                break
                
        if not member:
            print("No member found with this ID!")
            return False
            
        # Find book
        book = None
        for b in self.books:
            if b.isbn == isbn:
                book = b
                break
        if not book:
            print("No book found with this ISBN!")
            return False
            
        if book.status != "Available":
            print("This book is not currently available!")
            return False

        # Calculate due date (14 days from today)
        today = date.today()
        due_date = today + datetime.timedelta(days=14)
        
        # Perform borrowing
        book.status = "Borrowed"
        member.borrow_book(book, due_date)
        print(f"Book borrowed successfully. Due date: {due_date}")
        return True
        
    def return_book(self, member_id, isbn):
        # Find member
        member = None
        for m in self.members:
            if m.member_id == member_id:
                member = m
                break
                
        if not member:
            print("No member found with this ID!")
            return False
            
        # Check if member has borrowed this book
        returned = member.return_book(isbn)
        if not returned:
            print("This member hasn't borrowed this book!")
            return False
            
        # Find book and update its status
        for book in self.books:
            if book.isbn == isbn:
                book.status = "Available"
                break
        print("Book returned successfully.")
        return True
        
    def login(self, username, password, is_librarian=False):
        if is_librarian:
            if self.librarian.login(username, password):
                self.current_user = username
                self.is_librarian = True
                print("Librarian login successful.")
                return True
            else:
                print("Invalid username or password!")
                return False
        else:
            for member in self.members:
                if member.name == username and member.member_id == password:
                    self.current_user = member
                    self.is_librarian = False
                    print("Member login successful.")
                    return True
            print("Invalid username or password!")
            return False
            
    def logout(self):
        self.current_user = None
        self.is_librarian = False
        print("Logged out successfully.")

    def get_stats(self):
        total_books = len(self.books)
        available_books = len([b for b in self.books if b.status == "Available"])
        borrowed_books = total_books - available_books
        total_members = len(self.members)
        return {
            "total_books": total_books,
            "available_books": available_books,
            "borrowed_books": borrowed_books,
            "total_members": total_members
        }
        
    def show_member_books(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                if not member.borrowed_books:
                    print("This member hasn't borrowed any books.")
                    return #جلو گیری از ادامه الکی کد
                print(f"Books borrowed by {member.name}:") 
                for item in member.borrowed_books:
                    book = item["book"]
                    due_date = item["due_date"]
                    status = "Overdue" if due_date < date.today() else "On time"
                    print(f"- {book.title} (Author: {book.author}) - Due date: {due_date} - Status: {status}")
                return #متد پابان برسه و الکی نگرده خل شه
        print("No member found with this ID!")

def main():
    library = LibrarySystem() #یک شی ساخته شده از  این کلاس که رابط بین کاربر و کلاس اصلی ماست
    # Create some initial data for testing
    library.add_book("Advanced Python", "John Doe", "123456", "Programming")
    library.add_book("Algorithms", "Smith", "789012", "Computer Science")
    library.add_member("Ali Mohammadi", "1001")
    library.add_member("Fatemeh Zahra", "1002")
    
    while True: 
        print("\n--- Library Management System ---")
        if not library.current_user: #گر هیچ کاربری وارد سیستم نشده باشد مقدار خالی برگردون ینی فالس گلم
            print("1. Login as Librarian")
            print("2. Login as Member")
            print("3. Exit")
            choice = input("Please select an option: ")
            if choice == "1": #اگه یک زد متد لایبریری لاگین با پارامتر ایز لایبرریرن فعال مبشه که متصدی رو چک کنه 
                username = input("Username: ")
                password = input("Password: ")
                library.login(username, password, is_librarian=True)
            elif choice == "2":
                username = input("Member Name: ")            
                password = input("Member ID: ")
                if library.login(username, password):
                    member = library.current_user
                    overdue_books = member.get_overdue_books()
                    if overdue_books: #اگه لیست خالی نبود
                        print("\n--- Warning: You are facing a delay in returning the following books. ---")
                        for item in overdue_books:
                            book = item["book"]
                            due_date = item["due_date"]
                            print(f"- title : {book.title} (due_date : {due_date})")
            elif choice == "3":
                print("Thank you for using the Library System. Goodbye!")
                break
            else:
                print("Invalid option! Please enter a number between 1-3.")
        elif library.is_librarian: #وقتی شرط اول برقرار نشد ینی کاربر لاگین کرد! میاد تو این
            print("\n--- Librarian Menu ---")
            print("1. Add New Book")
            print("2. Remove Book")
            print("3. Register New Member")
            print("4. Remove Member")
            print("5. View All Books")
            print("6. View All Members")
            print("7. Search Books")
            print("8. Library Statistics")
            print("9. Logout")
            choice = input("Please select an option: ")
            if choice == "1":
                title = input("Book Title: ")
                author = input("Author: ")
                isbn = input("ISBN: ")
                category = input("Category: ")
                library.add_book(title, author, isbn, category)
            elif choice == "2":
                isbn = input("Enter ISBN of book to remove: ")
                library.remove_book(isbn)
            elif choice == "3":
                name = input("New Member Name: ")
                member_id = input("Member ID: ")
                library.add_member(name, member_id)
            elif choice == "4":
                member_id = input("Enter Member ID to remove: ")
                library.remove_member(member_id)
            elif choice == "5":
                print("\n--- All Books ---")
                for book in library.books:
                    print(book)
            elif choice == "6":
                print("\n--- All Members ---")
                for member in library.members:
                    print(member)
            elif choice == "7":
                keyword = input("Search term (title or author): ")
                results = library.search_books(keyword)
                if results:
                    print("\n--- Search Results ---")
                    for book in results:
                        print(book)
                else:
                    print("No books found matching your search.")
            elif choice == "8":
                stats = library.get_stats()
                print("\n--- Library Statistics ---")
                print(f"Total Books: {stats['total_books']}")
                print(f"Available Books: {stats['available_books']}")
                print(f"Borrowed Books: {stats['borrowed_books']}")
                print(f"Total Members: {stats['total_members']}")
            elif choice == "9":
                library.logout()
            else:
                print("Invalid option! Please enter a number between 1-9.")
        else:  # وقتی شرط ایز لایبررین هم برقرار نباشه میاد تو تنها حالت مونده که ممبر عادیه
            member = library.current_user
            print(f"\n--- Member Menu ({member.name}) ---")
            print("1. View Available Books")
            print("2. Search Books")
            print("3. Borrow a Book")
            print("4. Return a Book")
            print("5. View My Borrowed Books")
            print("6. Logout")
            choice = input("Please select an option: ")
            if choice == "1":
                available_books = [b for b in library.books if b.status == "Available"]
                if available_books:
                    print("\n--- Available Books ---")
                    for book in available_books:
                        print(book)
                else:
                    print("No books currently available.")
            elif choice == "2":
                keyword = input("Search term (title or author): ")
                results = library.search_books(keyword)
                if results: #چک میکنه که ریزالت خالیه یا نه که تورو برگردونه یات فالس
                    print("\n--- Search Results ---")
                    for book in results:
                        print(book)
                else:
                    print("No books found matching your search.")
            elif choice == "3":
                isbn = input("Enter ISBN of book to borrow: ")
                library.borrow_book(member.member_id, isbn)
            elif choice == "4":
                isbn = input("Enter ISBN of book to return: ")
                library.return_book(member.member_id, isbn)
            elif choice == "5":
                library.show_member_books(member.member_id)
            elif choice == "6":
                library.logout()
            else:
                print("Invalid option! Please enter a number between 1-6.")

if __name__ == "__main__": #میگه کدو وقتی اجرا کن که این فایل به صورت مستقیم اجرا شده باشه  
    main()