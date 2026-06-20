# Crixsoft Solution – Expense Tracker Project

📌 **Internship Project 2 | Python Development**
🏢 Completed as part of the **Crixsoft Solution** Python Development Internship.

## 📖 About

A command-line expense tracker built in Python that lets users add,
categorize, view, and delete expenses. It provides spending insights and
summaries broken down by category and by month. All data persists locally
in a JSON file (`expenses.json`) between sessions.

## ✨ Features

- Add expenses with amount, description, category, and date
- View all recorded expenses sorted by date
- Summary view: total spend, breakdown by category (with percentage bars),
  and breakdown by month
- Delete individual expenses
- Local JSON persistence — no database setup required

## 🛠️ Tech Stack

- Python 3 (standard library only — `json`, `os`, `datetime`, `collections`)

## ⚙️ Installation

```bash
git clone https://github.com/<your-username>/CrixsoftSolution_ExpenseTracker.git
cd CrixsoftSolution_ExpenseTracker
```

No external dependencies needed — just Python 3.

## ▶️ Usage

```bash
python expense_tracker.py
```

Then follow the on-screen menu:

```
1. Add expense
2. View all expenses
3. View summary (by category & month)
4. Delete an expense
5. Exit
```

## 📂 Sample Output

```
By category:
  Food           $   145.50 ( 38.2%) ###################
  Transport      $    62.00 ( 16.3%) ########
  Housing        $   120.00 ( 31.5%) ###############

By month:
  2026-06: $327.50
```

## 🎯 What I Learned

- Building interactive CLI applications with input validation
- Persisting structured data with JSON
- Aggregating and summarizing data using `collections.defaultdict`
- Designing a simple, user-friendly menu-driven program flow

## 👤 Author

Built as part of the **Crixsoft Solution** internship program.
🔗 [Crixsoft Solution on LinkedIn](https://www.linkedin.com/company/crixsoft-solution)
