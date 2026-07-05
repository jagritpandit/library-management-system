from datetime import date,timedelta
from loan import Loan
from book import Book
from member import Member
import json

class Library:
    def __init__(self):
        self.__books = {}
        self.__members = {}
        self.__loans = []

    def add_book(self, book):
        self.__books[book.book_id] = book

    def find_book(self, book_id):
        if book_id in self.__books:
            return self.__books.get(book_id)
        
    def add_member(self, member):
        self.__members[member.member_id] = member
    
    def find_member(self,member_id):
        if member_id in self.__members:
            return self.__members.get(member_id)
        
    def borrow_book(self, member_id, book_id):
        member = self.find_member(member_id)
        if member is None:
            return False
        book = self.find_book(book_id)
        if book is None:
            return False
        if not book.is_available():
            return False
        borrow_date = date.today()
        due_date = borrow_date + timedelta(days=14)
        loan = Loan(member, book, borrow_date, due_date)
        if not member.add_loan(loan):
            return False
        if not book.reduce_copy():
            return False
        self.__loans.append(loan)
        return True
    
    def return_book(self, member_id, book_id):
        member = self.find_member(member_id)
        if member is None:
            return False

        book = self.find_book(book_id)
        if book is None:
            return False

        loan = member.find_active_loan(book)
        if loan is None:
            return False

        loan.mark_returned()
        book.increase_copy()
        member.remove_loan(loan)

        return True
        
    def get_overdue_loans(self, today):
        overdue_loans = []

        for loan in self.__loans:
            if loan.is_overdue(today):
                overdue_loans.append(loan)

        return overdue_loans 
    
    def extend_loan(self, member_id, book_id, new_due_date):
        member = self.find_member(member_id)
        if member is None:
            return False

        book = self.find_book(book_id)
        if book is None:
            return False

        loan = member.find_active_loan(book)
        if loan is None:
            return False

        if new_due_date <= loan.due_date:
            return False

        loan.extend_due_date(new_due_date)
        return True
    
    def get_member_loan_history(self, member_id):
        member = self.find_member(member_id)
        if member is None:
            return False

        loan_history = []

        for loan in self.__loans:
            if loan.member == member:
                loan_history.append(loan)

        return loan_history 
    
    def find_books_by_title(self, title):
        matching_books = []

        for book in self.__books.values():
            if title.lower() in book.title.lower():
                matching_books.append(book)

        return matching_books   
    
    def find_books_by_author(self, author):
        matching_books = []

        for book in self.__books.values():
            if author.lower() in book.author.lower():
                matching_books.append(book)

        return matching_books
    
    def list_available_books(self):
        available_books = []

        for book in self.__books.values():
            if book.is_available():
                available_books.append(book)

        return available_books
    

    def save_books(self, filename):
        books_data = []

        for book in self.__books.values():
            books_data.append(book.to_dict())

        with open(filename, "w") as file:
            json.dump(books_data, file)

    def load_books(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)

        for book_data in data:
            book = Book(
            book_data["book_id"],
            book_data["shelf"],
            book_data["rows"],
            book_data["title"],
            book_data["author"],
            book_data["copies"]
            )

            self.add_book(book)

    
    def load_members(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)

            for member_data in data:
                member = Member(
                member_data["member_id"],
                member_data["name"],
                member_data["phone_number"]
                )

                self.add_member(member)

    def save_loans(self, filename):
        loans_data = []

        for loan in self.__loans:
            loans_data.append(loan.to_dict())

        with open(filename, "w") as file:
            json.dump(loans_data, file)

    def load_loans(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)

            for loan_data in data:
                member = self.find_member(loan_data["member_id"])
                book = self.find_book(loan_data["book_id"])

                borrow_date = date.fromisoformat(loan_data["borrow_date"])
                due_date = date.fromisoformat(loan_data["due_date"])

                loan = Loan(member, book, borrow_date, due_date)

                if loan_data["returned"]:
                    loan.mark_returned()
                else:
                    member.add_loan(loan)

                self.__loans.append(loan)