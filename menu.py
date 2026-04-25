from library.add_books import add_books
from library.show_books import show_books
from library.issue_book import issue_book 
from library.return_book import return_book
def library():
  while True:
    print("\n--------MENU------")

    print("1. Add Books")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")
    choice=int(input("enter your chioce:"))
    if choice==1:
      add_books()
    elif choice==2:
      show_books()
    elif choice==3:
      issue_book()
    elif choice==4:
      return_book()    
    elif choice==5:
      print("THANK YOU!!!")  
      break
    else:
      print("Invalid choice")