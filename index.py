# Part 1: Set Operations 

numbers = [1, 2, 3, 4, 5, 3, 2, 6, 7]
unique_numbers = set(numbers)
print("Unique numbers:", unique_numbers)

# Add new elements
unique_numbers.add(10)
unique_numbers.update([11, 12])
print("After adding elements:", unique_numbers)

# Remove elements
unique_numbers.remove(2)   # removes 2
unique_numbers.discard(99) # safe remove
print("After removing elements:", unique_numbers)

# Another set for operations
other_set = {5, 6, 7, 8, 9, 10}

print("Union:", unique_numbers | other_set)
print("Intersection:", unique_numbers & other_set)
print("Difference:", unique_numbers - other_set)

# Part 2: Library System 

library = {}

# Adding sample books
library["The Great Gatsby"] = {"Author": "F. Scott Fitzgerald", "Year": 1925, "Genre": "Novel"}
library["1984"] = {"Author": "George Orwell", "Year": 1949, "Genre": "Dystopian"}
library["To Kill a Mockingbird"] = {"Author": "Harper Lee", "Year": 1960, "Genre": "Fiction"}
library["Pride and Prejudice"] = {"Author": "Jane Austen", "Year": 1813, "Genre": "Romance"}

# Display all books sorted by title
print("\nAll Books (sorted by title):")
for title, details in sorted(library.items(), key=lambda x: x[0]):
    print(f"{title} - {details['Author']} ({details['Year']}) [{details['Genre']}]")

# Search by author
print("\nSearch by author 'George Orwell':")
for title, details in library.items():
    if "George Orwell".lower() in details["Author"].lower():
        print(f"{title} - {details['Author']} ({details['Year']}) [{details['Genre']}]")

# Remove a book
print("\nRemoving '1984':")
if "1984" in library:
    del library["1984"]
    print("Book '1984' removed.")
else:
    print("Book not found.")

# Display all books sorted by author
print("\nAll Books (sorted by author):")
for title, details in sorted(library.items(), key=lambda x: x[1]["Author"]):
    print(f"{title} - {details['Author']} ({details['Year']}) [{details['Genre']}]")