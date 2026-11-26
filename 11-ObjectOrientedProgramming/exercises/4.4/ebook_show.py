from ebook import Ebook


def main():
    book = Ebook("Dune", "Frank Herbert", 412)
    book.open()
    book.show_status()

    book.next_page()
    book.next_page()
    book.next_page()
    book.show_status()

    book.close()
    book.next_page()


if __name__ == "__main__":
    main()
