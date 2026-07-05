class Member:
    def __init__(self,member_id,name,phone_number):
        self.__member_id=member_id
        self.__name=name
        self.__phone_number=phone_number
        self.__active_loans = []

    def can_borrow(self):
        return len(self.__active_loans) < 3
    
    def add_loan(self,loan):
        if self.can_borrow():
            self.__active_loans.append(loan)
            return True
        return False
    
    def remove_loan(self,loan):
        try:
            self.__active_loans.remove(loan)
            return True
        except ValueError:
            return False
    
    @property
    def member_id(self):
        return self.__member_id
    
    def find_active_loan(self, book):
     for loan in self.__active_loans:
        if book == loan.book and not loan.returned:
            return loan
     return None