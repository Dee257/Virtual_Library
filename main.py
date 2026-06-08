# from datetime import datetime, timedelta

# from database import (
#     create_table,
#     add_book,
#     get_all_books,
#     get_book_by_title,
#     update_progress,
# )

# from recommendation import (
#     recommend_books,
#     smart_search,
# )


# create_table()


# while True:

#     print("\n" + "=" * 50)
#     print("AI VIRTUAL LIBRARY")
#     print("=" * 50)

#     print("1. Add Book")
#     print("2. View Library")
#     print("3. Update Reading Progress")
#     print("4. Completion Prediction")
#     print("5. Book Recommendation")
#     print("6. Smart Search")
#     print("7. Reading Coach")
#     print("8. Exit")

#     choice = input("\nEnter choice: ")

#     # -------------------------------------------------
#     # ADD BOOK
#     # -------------------------------------------------

#     if choice == "1":

#         title = input("Title: ")
#         author = input("Author: ")
#         genre = input("Genre: ")
#         pages = int(input("Pages: "))

#         add_book(
#             title,
#             author,
#             genre,
#             pages,
#         )

#         print("Book added successfully.")

#     # -------------------------------------------------
#     # VIEW LIBRARY
#     # -------------------------------------------------

#     elif choice == "2":

#         books = get_all_books()

#         if not books:
#             print("No books found.")
#             continue

#         print("\nLibrary Books\n")

#         for book in books:

#             print(
#                 f"{book[0]}. "
#                 f"{book[1]} | "
#                 f"{book[2]} | "
#                 f"{book[3]} | "
#                 f"{book[4]} pages"
#             )

#     # -------------------------------------------------
#     # UPDATE PROGRESS
#     # -------------------------------------------------

#     elif choice == "3":

#         title = input(
#             "Enter book title: "
#         )

#         current_page = int(
#             input("Current Page: ")
#         )

#         pages_per_day = int(
#             input(
#                 "Pages Read Per Day: "
#             )
#         )

#         update_progress(
#             title,
#             current_page,
#             pages_per_day,
#         )

#         print(
#             "Progress updated."
#         )

#     # -------------------------------------------------
#     # COMPLETION PREDICTION
#     # -------------------------------------------------

#     elif choice == "4":

#         title = input(
#             "Enter book title: "
#         )

#         book = get_book_by_title(
#             title
#         )

#         if not book:
#             print("Book not found.")
#             continue

#         total_pages = book[4]
#         current_page = book[5]
#         pages_per_day = book[6]

#         if pages_per_day <= 0:
#             print(
#                 "Update pages/day first."
#             )
#             continue

#         remaining_pages = (
#             total_pages -
#             current_page
#         )

#         days_required = (
#             remaining_pages /
#             pages_per_day
#         )

#         completion_date = (
#             datetime.now()
#             +
#             timedelta(
#                 days=days_required
#             )
#         )

#         progress = (
#             current_page /
#             total_pages
#         ) * 100

#         print("\nBook:", book[1])

#         print(
#             f"Progress: "
#             f"{progress:.2f}%"
#         )

#         print(
#             f"Remaining Pages: "
#             f"{remaining_pages}"
#         )

#         print(
#             "Expected Finish:",
#             completion_date.strftime(
#                 "%d-%m-%Y"
#             ),
#         )

#     # -------------------------------------------------
#     # RECOMMENDATIONS
#     # -------------------------------------------------

#     elif choice == "5":

#         title = input(
#             "Enter book title: "
#         )

#         books = get_all_books()

#         recommendations = (
#             recommend_books(
#                 books,
#                 title,
#             )
#         )

#         if not recommendations:
#             print(
#                 "No recommendations."
#             )

#         else:

#             print(
#                 "\nRecommended Books:"
#             )

#             for name, score in (
#                 recommendations
#             ):
#                 print(
#                     f"{name}"
#                     f" ({score:.2f})"
#                 )

#     # -------------------------------------------------
#     # SMART SEARCH
#     # -------------------------------------------------

#     elif choice == "6":

#         query = input(
#             "Describe book: "
#         )

#         books = get_all_books()

#         if not books:
#             print(
#                 "Library empty."
#             )
#             continue

#         result = smart_search(
#             books,
#             query,
#         )

#         print("\nBest Match")

#         print(
#             f"Title : {result[1]}"
#         )

#         print(
#             f"Author: {result[2]}"
#         )

#         print(
#             f"Genre : {result[3]}"
#         )

#         print(
#             f"Pages : {result[4]}"
#         )

#     # -------------------------------------------------
#     # READING COACH
#     # -------------------------------------------------

#     elif choice == "7":

#         title = input(
#             "Enter book title: "
#         )

#         book = get_book_by_title(
#             title
#         )

#         if not book:
#             print(
#                 "Book not found."
#             )
#             continue

#         progress = (
#             book[5] /
#             book[4]
#         ) * 100

#         print("\nReading Coach")

#         if progress < 25:

#             print(
#                 "You are just getting "
#                 "started. Read "
#                 "15-20 pages daily."
#             )

#         elif progress < 75:

#             print(
#                 "Great progress. "
#                 "Maintain your pace."
#             )

#         else:

#             print(
#                 "Almost finished. "
#                 "Keep pushing!"
#             )

#     # -------------------------------------------------
#     # EXIT
#     # -------------------------------------------------

#     elif choice == "8":

#         print(
#             "Thank you for using "
#             "Virtual Library."
#         )

#         break

#     else:

#         print(
#             "Invalid choice."
#         )

import tkinter as tk

from gui import VirtualLibraryGUI

root = tk.Tk()

app = VirtualLibraryGUI(root)

root.mainloop()