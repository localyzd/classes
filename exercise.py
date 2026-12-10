# Classes Practice Exercise: Book Class

# ============================================================================
# Task 1: Define the Book Class
# ============================================================================
# Define a class called `Book` with the following attributes:
# - title (a string)
# - author (a string)
# - year_published (an integer)
# - genre (a string)
#
# Add the following methods:
# - display_info: Return a string containing the book's details in a readable format.
# - update_year: Update the year_published attribute.

class Book:
    # Write your code here
    def __init__(self, title, author, year_published, genre):
        self._title = title
        self._author = author
        self._year_published = year_published
        self._genre = genre
    

    def display_info(self):
        return "\nTitle: {}\nAuthor: {}\nYear Published: {}\nGenre: {}".format(self._title, self._author, self._year_published, self._genre)

    def update_year(self, new_year):
        self._year_published = new_year


# ============================================================================
# Task 2: Create Book Objects
# ============================================================================
# Create three different Book objects with different values for their attributes.

book1 = Book("Red Rising", "Pierce Brown", 2014, "Science Fiction")
book2 = Book("The Name of the Wind", "Patrick Rothfuss", 2007, "Fantasy")
book3 = Book("Thirteen Reasons Why", "Jay Asher", 2007, "Fiction")


# ============================================================================
# Task 3: Use the Methods
# ============================================================================
# Use the display_info and update_year methods on your Book objects and print the results.

print(book1.display_info())
print(book2.display_info())
print(book3.display_info())

book1.update_year(2010)
book2.update_year(2013)
book3.update_year(1997)

print(book1.display_info())
print(book2.display_info())
print(book3.display_info())
