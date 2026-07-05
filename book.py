class Book:
    def __init__(self,book_id,shelf,rows,title,author,copies):
        self.__book_id = book_id
        self.__shelf = shelf
        self.__rows = rows
        self.__title = title
        self.__author = author 
        self.__copies = copies
        
    @property
    def book_id(self):
        return self.__book_id
     
    @property
    def shelf(self):
        return self.__shelf
    
    @property
    def rows(self):
        return self.__rows
    
    @property
    def title(self):
        return self.__title
    
    @property
    def author(self):
        return self.__author
    
    @property
    def copies(self):
        return self.__copies
    
    def is_available(self):
        if self.__copies > 0:
            return True
        else:
            return False
    
    def reduce_copy(self):
        if self.__copies < 1:
            return False
        else:
            self.__copies -= 1
            return True
        
    def increase_copy(self):
        self.__copies += 1

    def update_location(self,shelf,rows):
        self.__shelf = shelf
        self.__rows = rows

    def to_dict(self):
        return {
        "book_id": self.book_id,
        "shelf": self.shelf,
        "rows": self.rows,
        "title": self.title,
        "author": self.author,
        "copies": self.copies
     }

