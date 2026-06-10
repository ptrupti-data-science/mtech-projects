# Semester 1 | Mini Project | DBMS & SQL — Library Management System

![Semester](https://img.shields.io/badge/Semester-1-blue)
![Type](https://img.shields.io/badge/Type-Mini%20Project-green)
![Subject](https://img.shields.io/badge/Subject-DBMS%20%26%20SQL-orange)

## Problem Statement

Design and implement a relational database for a Library Management System. The project covers schema design, DDL, DML, joins, subqueries, views, stored procedures, and window functions.

## Database Schema

```
Books        (book_id, title, author, genre, year_published, available_copies)
Members      (member_id, name, email, phone, join_date, membership_type)
Loans        (loan_id, book_id, member_id, loan_date, due_date, return_date, fine)
Authors      (author_id, name, nationality, birth_year)
Categories   (category_id, category_name, description)
```

## Topics Covered

- Database design and normalization (3NF)
- DDL — CREATE, ALTER, DROP
- DML — INSERT, UPDATE, DELETE, SELECT
- Joins — INNER, LEFT, RIGHT, FULL OUTER
- Subqueries and correlated subqueries
- Aggregate functions and GROUP BY
- Window functions — ROW_NUMBER, RANK, LAG, LEAD
- Views and stored procedures
- Indexes for performance

## Project Structure

```
dbms-sql-library-management/
├── sql/
│   ├── 01_schema.sql          # Table creation and constraints
│   ├── 02_insert_data.sql     # Sample data
│   ├── 03_queries.sql         # All analysis queries
│   ├── 04_views.sql           # Views
│   └── 05_window_functions.sql # Window function exercises
├── README.md
└── erd.md                     # Entity Relationship Description
```

## Setup (MySQL)

```sql
-- Run in order:
source sql/01_schema.sql;
source sql/02_insert_data.sql;
source sql/03_queries.sql;
```

## Tech Stack

- MySQL 8.0
- SQL (DDL, DML, DCL)
