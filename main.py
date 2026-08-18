from book import Book
from member import Member
from library_manager import BookManager, MemberManager, IssueManager
from file_handler import (
    load_books, save_books, load_members, save_members, load_records, save_records
)
from exceptions import (
    BookNotFoundError, DuplicateBookError,
    MemberNotFoundError, DuplicateMemberError,
    BookUnavailableError, IssueRecordNotFoundError
)


def print_menu():
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View All Issue Records")
    print("6. Search Books by Title")
    print("7. Filter Books by Genre")
    print("8. View Overdue Books")
    print("9. Add Member")
    print("10. View All Members")
    print("11. Exit")


def main():
    book_manager = BookManager()
    member_manager = MemberManager()
    issue_manager = IssueManager(book_manager, member_manager)

    book_manager.books = load_books()
    member_manager.members = load_members()
    issue_manager.records = load_records()

    def save_all():
        save_books(book_manager.get_all_books())
        save_members(member_manager.get_all_members())
        save_records(issue_manager.get_all_records())

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                bid = input("Book ID: ").strip()
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                genre = input("Genre: ").strip()
                isbn = input("ISBN: ").strip()
                copies = int(input("Total Copies: ").strip())
                book_manager.add_book(Book(bid, title, author, genre, isbn, copies, copies))
                save_all()
                print("Book added successfully.")

            elif choice == "2":
                for b in book_manager.get_all_books():
                    print(b)

            elif choice == "3":
                bid = input("Book ID to issue: ").strip()
                iid = input("Member ID: ").strip()
                record = issue_manager.issue_book(bid, iid)
                save_all()
                print(f"Book issued. Record: {record}")

            elif choice == "4":
                iid = input("Issue ID to return: ").strip()
                record = issue_manager.return_book(iid)
                save_all()
                print(f"Book returned. Record: {record}")

            elif choice == "5":
                for r in issue_manager.get_all_records():
                     print(r)

            elif choice == "6":
                keyword = input("Title keyword: ").strip()
                for b in book_manager.search_by_title(keyword):
                    print(b)
                

            elif choice == "7":
                genre = input("Genre: ").strip()
                for b in book_manager.filter_by_genre(genre):
                    print(b)
                

            elif choice == "8":
                for r in issue_manager.get_overdue_records():
                    print(r)

            elif choice == "9":
                mid = input("Member ID: ").strip()
                name = input("Name: ").strip()
                age = int(input("Age: ").strip())
                email = input("Email: ").strip()
                phone = input("Phone: ").strip()
                join_date = input("Join Date (YYYY-MM-DD): ").strip()
                mtype = input("Membership Type: ").strip()
                member_manager.add_member(Member(mid, name, age, email, phone, join_date, mtype))
                save_all()
                print("Member added successfully.")
                
                                                  
            elif choice == "10":
                for m in member_manager.get_all_members():
                    print(m)

            elif choice == "11":
                print("Goodbye!")
                break

            else:
                print("Invalid choice, try again.")


        except (BookNotFoundError, DuplicateBookError, MemberNotFoundError,
                DuplicateMemberError, BookUnavailableError, IssueRecordNotFoundError) as e:
            print(f"Error: {e}")
        except ValueError:
            print("Error: please enter a valid number where expected.")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()








