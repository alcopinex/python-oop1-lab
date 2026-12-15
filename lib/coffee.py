#!/usr/bin/env python3

class Coffee:
    # __init__ runs automatically when you create a new Coffee
    def __init__(self, size, price):
        self.size = size    # this uses the setter below to check the value
        self.price = price  # save the price

    # Getter: lets us read coffee.size
    @property
    def size(self):
        return self._size

    # Setter: runs every time we set coffee.size = something
    @size.setter
    def size(self, value):
        # Only these three sizes are allowed
        if value == "Small" or value == "Medium" or value == "Large":
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Method to tip for the coffee
    def tip(self):
        print("This coffee is great, here's a tip!")
        self.price = self.price + 1  # tipping adds 1 to the price