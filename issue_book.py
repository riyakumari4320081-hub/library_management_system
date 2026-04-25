from library.add_books import books
issued_books=[]


def issue_book():
  if len(books)==0:
    print("No book Available")
    return
  print("\n Available Books")
  for b in books:
    print(b)
  name=input("\n Enter book name you want to issue:")
  if name in books:
    books.remove(name) 
    issued_books.append(name)
    print(name,"book is issued successfully") 
  else:
    print(name,"book is not available")