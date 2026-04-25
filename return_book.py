from library.issue_book import issued_books
from library.add_books import books 
from library.fine import calculate_fine
def return_book():
  name=input("Enter the book name you want to return")
  if name in issued_books:
    issued_books.remove(name)
    books.append(name)
    late_days=int(input("enter late days:"))
    fine=calculate_fine(late_days)
    print("Fine Ammount:",fine)

    print(name,"book is returned successfully")
  else:
    print(name,"book was not issued")  