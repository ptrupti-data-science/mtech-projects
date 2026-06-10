-- Semester 1 | DBMS & SQL Mini Project
-- Window Functions

USE library_db;

-- 1. Rank books by times borrowed within each category
SELECT b.title, c.category_name, COUNT(l.loan_id) AS borrows,
       RANK() OVER (PARTITION BY c.category_name ORDER BY COUNT(l.loan_id) DESC) AS rank_in_category
FROM Books b
JOIN Categories c ON b.category_id = c.category_id
LEFT JOIN Loans l ON b.book_id = l.book_id
GROUP BY b.title, c.category_name;

-- 2. Running total of fines per member (ordered by loan date)
SELECT m.name, l.loan_date, l.fine,
       SUM(l.fine) OVER (PARTITION BY m.member_id ORDER BY l.loan_date) AS running_total_fine
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
ORDER BY m.name, l.loan_date;

-- 3. LAG — days between consecutive loans for each member
SELECT m.name, l.loan_date,
       LAG(l.loan_date) OVER (PARTITION BY l.member_id ORDER BY l.loan_date) AS prev_loan_date,
       DATEDIFF(l.loan_date, LAG(l.loan_date) OVER (PARTITION BY l.member_id ORDER BY l.loan_date)) AS days_since_last_loan
FROM Loans l
JOIN Members m ON l.member_id = m.member_id;

-- 4. ROW_NUMBER — assign row number per member's loan history
SELECT ROW_NUMBER() OVER (PARTITION BY l.member_id ORDER BY l.loan_date) AS loan_seq,
       m.name, b.title, l.loan_date
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
JOIN Books   b ON l.book_id   = b.book_id;

-- 5. NTILE — divide members into quartiles by total loans
SELECT m.name, COUNT(l.loan_id) AS total_loans,
       NTILE(4) OVER (ORDER BY COUNT(l.loan_id) DESC) AS quartile
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
GROUP BY m.name;
