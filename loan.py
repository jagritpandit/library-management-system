from datetime import date
class Loan:
    def __init__(self,member, book, borrow_date, due_date):
        self.__borrow_date = borrow_date
        self.__due_date = due_date 
        self.__member=member
        self.__book=book
        self.__returned = False
        
    def extend_due_date(self,new_due_date):
        self.__due_date = new_due_date

    @property
    def member(self):
        return self.__member

    @property
    def book(self):
        return self.__book

    @property
    def borrow_date(self):
        return self.__borrow_date

    @property
    def due_date(self):
        return self.__due_date
    
    @property
    def returned(self):
        return self.__returned

    def mark_returned(self):
        self.__returned = True

    def is_overdue(self, today):
        if self.returned:
            return False

        if today > self.due_date:
            return True

        return False
