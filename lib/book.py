#!/usr/bin/env python3

class Book:
    # __init__ runs automatically when you create a new Book
    def __init__(self, title, page_count):
        self.title = title            # save the title
        self.page_count = page_count  # this uses the setter below to check the value

    # Getter: lets us read book.page_count
    @property
    def page_count(self):
        return self._page_count

    # Setter: runs every time we set book.page_count = something
    @page_count.setter
    def page_count(self, value):
        # Only accept whole numbers
        if type(value) == int:
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Method to "turn the page"
    def turn_page(self):
        print("Flipping the page...wow, you read fast!")
        