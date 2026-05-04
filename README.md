# 📚 Limkokwing Library System

**PROG315 – Object-Oriented Programming 2**
Limkokwing University of Creative Technology – Sierra Leone
Semester 04 | March 2026 – July 2026

---

## Project Description

A digital library management system built in **pure Python** using `async` and `await`. It simulates searching for books, borrowing, returning, and tracking overdue fines. Multiple users can borrow books at the same time using `asyncio.gather()`.

---

## How to Run

No installation needed — uses Python's built-in `asyncio` library.

```bash
python library.py
```

---

## Features

- Search books by title or author
- Borrow books (due date auto-set to 14 days)
- Return books with automatic fine calculation (Le 5,000/day overdue)
- Check all overdue books
- Async multi-user demo — 3 users borrow at the same time

---

## Async Concepts Used

| Keyword | Purpose |
|---|---|
| `async def` | Marks a function as non-blocking |
| `await` | Pauses this task, lets other tasks run |
| `asyncio.gather()` | Runs multiple tasks simultaneously |
| `asyncio.sleep()` | Simulates a DB delay without blocking |
| `asyncio.run()` | Starts the async program |

---

## Technologies

- Python 3.7+
- asyncio (built-in)
- No external libraries required
