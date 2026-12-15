# Python-OOP-Library-Management-System
Console-based Library Management System built in Python using Object-Oriented Programming (OOP), featuring role-based access control (Librarian &amp; Member), book circulation, and automated overdue tracking.
# Library Management System (Python OOP)

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Paradigm](https://img.shields.io/badge/Paradigm-Object--Oriented%20Programming-green)
![Interface](https://img.shields.io/badge/Interface-CLI%20%2F%20Console-lightgrey)

A structured, console-based **Library Management System** developed in Python using **Object-Oriented Programming (OOP)** principles. The application models core library workflows with separated user roles, inventory validation, 14-day loan scheduling, and automated overdue detection.

---

## 🏗️ System Architecture & Classes

The system is modularized into four core classes:

* **`Book`**: Encapsulates book attributes (`title`, `author`, `isbn`, `category`, and `status`: `Available` / `Borrowed`) along with formatted string representation.
* **`Member`**: Tracks member credentials (`name`, `member_id`), active borrowed books with due dates, borrowing/returning actions, and overdue filtering (`get_overdue_books()`).
* **`Librarian`**: Handles administrator authentication (`username`, `password`) for privileged library operations.
* **`LibrarySystem`**: Acts as the central controller managing collections of books and members, duplicate ID/ISBN checks, keyword search, authentication state, 14-day loan date calculations via `datetime`, and summary statistics.

---

## ✨ Key Features

### 🔑 Role-Based Access Control
* **Librarian Portal:**
  * Add/remove books (with duplicate ISBN protection and active-loan deletion guard)
  * Register/remove members (prevents removal if a member still holds borrowed books)
  * View full catalog, member directory, keyword search, and real-time library statistics
* **Member Portal:**
  * Browse available books and search by keyword
  * Borrow books (automatically sets a **14-day due date**) and return borrowed items
  * View personal loan status (`On time` vs. `Overdue`) with automatic overdue alerts upon login

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/maamaadali/Python-OOP-Library-Management-System.git](https://github.com/maamaadali/Python-OOP-Library-Management-System.git)
   cd Python-OOP-Library-Management-System
