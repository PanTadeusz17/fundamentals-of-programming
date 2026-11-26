class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Pages: {self.pages}, Price: {self.price} PLN")


def main():
    book = Book("The Witcher", "Andrzej Sapkowski", 332, 48)
    book.display_info()


if __name__ == "__main__":
    main()
