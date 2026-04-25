from library.add_books import books
def show_books():
  if len(books)==0:
    print("BOOK IS NOT AVAILABLE")
  else:
    for b in books:
      print(b)  