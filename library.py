"""
PROG315 - Object-Oriented Programming 2
Assignment: Basic API structure with open-software
Part B  : Implementation (async / await)
Author  : [Your Name Here]
University: Limkokwing University of Creative Technology - Sierra Leone
"""

import asyncio
from datetime import datetime, timedelta
from typing import Optional

# ─────────────────────────────────────────────────────────────────────────────
# SIMULATED DATABASE  (plain Python dictionaries)
# ─────────────────────────────────────────────────────────────────────────────

books_db: dict[int, dict] = {
    1: {"id": 1, "title": "Clean Code",                  "author": "Robert C. Martin", "available": True},
    2: {"id": 2, "title": "Introduction to Algorithms",  "author": "Thomas H. Cormen", "available": True},
    3: {"id": 3, "title": "Python Crash Course",         "author": "Eric Matthes",     "available": True},
    4: {"id": 4, "title": "The Pragmatic Programmer",    "author": "David Thomas",     "available": True},
}

borrow_records_db: dict[int, dict] = {}
record_id_counter: int = 1

# ─────────────────────────────────────────────────────────────────────────────
# HELPER — simulates the delay of a real database query (non-blocking)
# ─────────────────────────────────────────────────────────────────────────────

async def simulate_db_query(seconds: float = 0.5) -> None:
    """
    Pauses THIS task only — other tasks keep running during the wait.
    This is what makes async different from normal (blocking) code.
    """
    await asyncio.sleep(seconds)


# ─────────────────────────────────────────────────────────────────────────────
# FUNCTION 1 — Search for books
# ─────────────────────────────────────────────────────────────────────────────

async def search_books(
    title: Optional[str] = None,
    author: Optional[str] = None
) -> None:
    """
    Simulates searching the library catalogue.
    Supports searching by title or author name.
    """
    print("\n SEARCHING BOOKS...")
    await simulate_db_query(0.4)   # non-blocking delay

    results: list[dict] = list(books_db.values())

    if title:
        results = [b for b in results if title.lower() in b["title"].lower()]
    if author:
        results = [b for b in results if author.lower() in b["author"].lower()]

    if results:
        print(f"   Found {len(results)} result(s):")
        for book in results:
            status: str = " Available" if book["available"] else " Borrowed Already"
            print(f"   [{book['id']}] {book['title']} — {book['author']}  |  {status}")
    else:
        print("   No books matched your search.")


# ─────────────────────────────────────────────────────────────────────────────
# FUNCTION 2 — Borrow a book
# ─────────────────────────────────────────────────────────────────────────────

async def borrow_book(user_name: str, book_id: int) -> None:
    """
    Allows a user to borrow a book.
    Marks the book as unavailable and saves a borrow record.
    Due date is 14 days from today. Fine: Le 5,000 per overdue day.
    """
    global record_id_counter

    print(f"\n {user_name} is trying to borrow book ID {book_id}...")
    await simulate_db_query(0.5)   # non-blocking delay

    # Check book exists
    if book_id not in books_db:
        print(f" Book ID {book_id} does not exist in the library.")
        return

    book: dict = books_db[book_id]

    # Check availability
    if not book["available"]:
        print(f"'{book['title']}' is already borrowed by someone else.")
        return

    # Mark book unavailable
    books_db[book_id]["available"] = False

    # Save borrow record
    borrow_date: datetime = datetime.now()
    due_date: datetime    = borrow_date + timedelta(days=14)

    record: dict = {
        "record_id"  : record_id_counter,
        "user_name"  : user_name,
        "book_id"    : book_id,
        "book_title" : book["title"],
        "borrow_date": borrow_date.strftime("%Y-%m-%d"),
        "due_date"   : due_date.strftime("%Y-%m-%d"),
        "returned"   : False,
    }

    borrow_records_db[record_id_counter] = record
    record_id_counter += 1

    print(f"   '{book['title']}' borrowed by {user_name}.")
    print(f"       Borrow date : {record['borrow_date']}")
    print(f"       Due date    : {record['due_date']}")
    print(f"       Record ID   : {record['record_id']}")


# ─────────────────────────────────────────────────────────────────────────────
# FUNCTION 3 — Return a book
# ─────────────────────────────────────────────────────────────────────────────

async def return_book(record_id: int) -> None:
    """
    Allows a user to return a borrowed book.
    Automatically calculates overdue fines at Le 5,000 per day.
    """
    print(f"\n Returning book for record ID {record_id}...")
    await simulate_db_query(0.5)   # non-blocking delay

    if record_id not in borrow_records_db:
        print(f"  Record ID {record_id} not found.")
        return

    record: dict = borrow_records_db[record_id]

    if record["returned"]:
        print(f"   Record ID {record_id} was already returned.")
        return

    # Calculate fine
    due_date: datetime = datetime.strptime(record["due_date"], "%Y-%m-%d")
    today: datetime    = datetime.now()
    fine: float        = 0.0
    overdue: bool      = False

    if today > due_date:
        overdue = True
        days_late: int = (today - due_date).days
        fine = days_late * 5000

    # Update record and make book available again
    borrow_records_db[record_id]["returned"] = True
    books_db[record["book_id"]]["available"] = True

    print(f"     '{record['book_title']}' returned by {record['user_name']}.")
    if overdue:
        print(f"    OVERDUE — Fine: Le {fine:,.0f}")
    else:
        print(f"  Returned on time. No fine!")


# ─────────────────────────────────────────────────────────────────────────────
# FUNCTION 4 — Check overdue books
# ─────────────────────────────────────────────────────────────────────────────

async def check_overdue() -> None:
    """
    Scans all borrow records and displays any overdue books with fines.
    Useful for library staff to monitor outstanding books.
    """
    print("\n  CHECKING OVERDUE BOOKS...")
    await simulate_db_query(0.3)   # non-blocking delay

    today: datetime          = datetime.now()
    overdue_list: list[dict] = []

    for record in borrow_records_db.values():
        if record["returned"]:
            continue
        due_date: datetime = datetime.strptime(record["due_date"], "%Y-%m-%d")
        if today > due_date:
            days_late: int = (today - due_date).days
            overdue_list.append({
                **record,
                "days_overdue": days_late,
                "fine_leones" : days_late * 5000,
            })

    if overdue_list:
        print(f"   {len(overdue_list)} overdue book(s) found:")
        for r in overdue_list:
            print(f"   - {r['user_name']} | '{r['book_title']}'"
                  f" | {r['days_overdue']} day(s) late"
                  f" | Fine: Le {r['fine_leones']:,.0f}")
    else:
        print("   No overdue books at the moment.")


# ─────────────────────────────────────────────────────────────────────────────
# ASYNC DEMO — Multiple users at the SAME TIME using asyncio.gather()
# ─────────────────────────────────────────────────────────────────────────────

async def multi_user_demo() -> None:
    """
    CORE ASYNC DEMONSTRATION
    ─────────────────────────
    asyncio.gather() runs all three borrow tasks SIMULTANEOUSLY.
    Without async, User 2 would have to wait for User 1 to finish,
    and User 3 would wait for both. With async/await, all three run
    at the same time — no user blocks another.
    """
    print("\n" + "=" * 60)
    print("  ASYNC DEMO: 3 USERS BORROWING AT THE SAME TIME")
    print("=" * 60)

    start_time: float = asyncio.get_event_loop().time()

    # asyncio.gather() — runs all three tasks concurrently (at the same time)
    await asyncio.gather(
        borrow_book("Mohamed Kamara", book_id=1),
        borrow_book("Fatima Conteh",  book_id=2),
        borrow_book("Ibrahim Sesay",  book_id=3),
    )

    end_time: float = asyncio.get_event_loop().time()
    elapsed: float  = end_time - start_time

    print(f"\n   All 3 requests completed in {elapsed:.2f}s")
    print("       (Blocking code would have taken ~1.5s — 0.5s × 3 users)")
    print("       Async handled all 3 at the same time!\n")


# ─────────────────────────────────────────────────────────────────────────────
# MAIN — Runs all functions in order
# ─────────────────────────────────────────────────────────────────────────────

async def main() -> None:

    print("=" * 60)
    print("  LIMKOKWING LIBRARY SYSTEM — PROG315 Part B")
    print("  Async / Await Demonstration in Pure Python")
    print("=" * 60)

    # 1. Search the catalogue
    await search_books(title="Python")

    # 2. One user borrows a book normally
    await borrow_book("Aminata Bangura", book_id=4)

    # 3. Three users borrow books at the same time (async demo)
    await multi_user_demo()

    # 4. Return a book (record ID 1 was Mohamed Kamara)
    await return_book(record_id=1)

    # 5. Check if any books are overdue
    await check_overdue()

    # 6. Search again to see updated availability
    await search_books()

    print("\n" + "=" * 60)
    print("  PROGRAM COMPLETE")
    print("=" * 60)


# Entry point
if __name__ == "__main__":
    asyncio.run(main())