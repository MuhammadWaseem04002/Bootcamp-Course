# Classes Book and Library. 
# Add, lend and return books. 
# Lending a lent book raises an error


class Book:
    def __init__(self,title,author,):
        self.title=title
        self.author=author
        self.is_lent=False
        
class Library:
    def __init__(self):
        
        self.books=[]
    
    # Add book
    def add_book(self):
        
        title=input("Title: ")
        author=input("Author: ")
        new_books=Book(title,author)
        self.books.append(new_books)
    
    # Show these books
    def show_books(self):
        for i in self.books:
             print(f"Title: {i.title}: Author: {i.author}")
          
    
    def lend_book(self):
        lendbook=input("Enter the title of the book which you want to lend: ")
        for i in self.books:
            if lendbook==i.title:
                if i.is_lent==False:
                    i.is_lent=True
                    print("Book successfully lended")
                    break
                else:
                    raise ValueError("Book not available")
        
        else:
           print("No book with that title")  


    def return_book(self):
        return_book=input("Enter the title you want to return: ")
        for i in self.books:
            if return_book==i.title:
                if i.is_lent==True:
                    i.is_lent=False
                    print("Book returned successfully Thanks! ")
                    break
                else:
                    raise ValueError("Book already returned")
        else:
            print("No book with this title")
                    
        
        
        
lib=Library()
lib.add_book()
lib.show_books()
lib.lend_book()
lib.return_book()