class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def show_info(self):
        print(f"کتاب: {self.title}، نویسنده: {self.author}، سال: {self.year}")


my_book = Book("کتاب من", "نویسنده", 2024)
my_book.show_info()

second_book = Book("پایتون برای همه", "چارلز سورن", 2020)
second_book.show_info()

Books = [my_book, second_book]

for Book in Books:
    Book.show_info()
