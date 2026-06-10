-- Semester 1 | DBMS & SQL Mini Project
-- Library Management System — Analysis Queries

USE library_db;

-- 1. List all books with author names and categories
SELECT b.title, a.name AS author, c.category_name, b.year_published, b.available_copies
FROM Books b
JOIN Authors    a ON b.author_id   = a.author_id
JOIN Categories c ON b.category_id = c.category_id
ORDER BY b.title;

-- 2. Members with active (unreturned) loans
SELECT m.name AS member, b.title AS book, l.loan_date, l.due_date
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
JOIN Books   b ON l.book_id   = b.book_id
WHERE l.return_date IS NULL;

-- 3. Total fines collected per member
SELECT m.name, SUM(l.fine) AS total_fine
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
GROUP BY m.name
ORDER BY total_fine DESC;

-- 4. Most borrowed books
SELECT b.title, COUNT(l.loan_id) AS times_borrowed
FROM Loans l
JOIN Books b ON l.book_id = b.book_id
GROUP BY b.title
ORDER BY times_borrowed DESC;

-- 5. Books never borrowed (LEFT JOIN)
SELECT b.title, a.name AS author
FROM Books b
JOIN Authors a ON b.author_id = a.author_id
LEFT JOIN Loans l ON b.book_id = l.book_id
WHERE l.loan_id IS NULL;

-- 6. Members who borrowed more than 1 book
SELECT m.name, COUNT(l.loan_id) AS total_loans
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
GROUP BY m.name
HAVING COUNT(l.loan_id) > 1;

-- 7. Overdue loans (returned late)
SELECT m.name, b.title, l.due_date, l.return_date,
       DATEDIFF(l.return_date, l.due_date) AS days_overdue, l.fine
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
JOIN Books   b ON l.book_id   = b.book_id
WHERE l.return_date > l.due_date;

-- 8. Books by category count
SELECT c.category_name, COUNT(b.book_id) AS book_count
FROM Categories c
LEFT JOIN Books b ON c.category_id = b.category_id
GROUP BY c.category_name
ORDER BY book_count DESC;

-- 9. Authors with multiple books in library
SELECT a.name, COUNT(b.book_id) AS books_in_library
FROM Authors a
JOIN Books b ON a.author_id = b.author_id
GROUP BY a.name
HAVING COUNT(b.book_id) > 1;

-- 10. Subquery: Members who borrowed books published before 2000
SELECT DISTINCT m.name
FROM Members m
WHERE m.member_id IN (
    SELECT l.member_id FROM Loans l
    JOIN Books b ON l.book_id = b.book_id
    WHERE b.year_published < 2000
);
