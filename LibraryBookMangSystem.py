book_ids = list(range(101,111))
print("Book ID's: ", book_ids)

print("To check if Book Title Contains Vowels or not!")

book_title = "Python Programming"
vowels = "aeiouAEIOU"
contains_Vowels = False

for ch in book_title:
    if ch in vowels:
        contains_vowels = True
        break

if contains_vowels:
    print("Book: ",book_title," Contains Vowels.")
else:
    print("Book: ",book_title," do not Contain Vowels.")

print("\n --- Listing Books ---")
books = ["Python", "Cloud", "SEPM"]
for book in books:
    print(book)

print("\n--- Traversing Book-Author Dictionary ---")

book_author = {"Python": "Alka Malewar", "Cloud": "Rutuja More", "Business Statistics": "Satish Kulkarni", "SEPM": "Priyanka"}
for book in book_author.values():
    print(book," is Written by Author: ")

     