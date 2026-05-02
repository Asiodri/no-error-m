class book:
    def __init__(self, title, author, year, pages, genre):
        self.title = title
        self.author = author
        self.year = year
        self.pages = pages
        self.genre = genre


    def info(self):
        return (f"название: {self.title}\n"
                f"автор: {self.author}\n"
                f"год издания: {self.year}\n"
                f"страниц: {self.pages}\n"
                f"жанр: {self.genre}")

    def long(self):
        if self.pages >= 800:
            print("это очень длинная книга")



book.title=input("ваша книга")
book.author=input("автор этой книги")
book.year=int(input("год создания этой книги"))
book.pages=int(input("кол-во страниц"))
book.genre=input("жанр книги")
my_book1 =book
my_book2 =book
print(my_book1.info(book))
print(my_book2.info(book))
my_book1.long(book)
