-- Semester 1 | DBMS & SQL Mini Project
-- Views and Stored Procedures

USE library_db;

-- View: Active loans summary
CREATE OR REPLACE VIEW active_loans_view AS
SELECT l.loan_id, m.name AS member, b.title AS book,
       l.loan_date, l.due_date,
       DATEDIFF(CURDATE(), l.due_date) AS days_overdue
FROM Loans l
JOIN Members m ON l.member_id = m.member_id
JOIN Books   b ON l.book_id   = b.book_id
WHERE l.return_date IS NULL;

-- View: Book availability
CREATE OR REPLACE VIEW book_availability_view AS
SELECT b.title, a.name AS author, c.category_name,
       b.available_copies,
       CASE WHEN b.available_copies > 0 THEN 'Available' ELSE 'Checked Out' END AS status
FROM Books b
JOIN Authors a    ON b.author_id   = a.author_id
JOIN Categories c ON b.category_id = c.category_id;

-- Stored procedure: Return a book and calculate fine
DELIMITER $$
CREATE PROCEDURE return_book(IN p_loan_id INT, IN p_return_date DATE)
BEGIN
    DECLARE v_due_date    DATE;
    DECLARE v_book_id     INT;
    DECLARE v_fine        DECIMAL(6,2) DEFAULT 0.00;
    DECLARE v_days_late   INT;

    SELECT due_date, book_id INTO v_due_date, v_book_id
    FROM Loans WHERE loan_id = p_loan_id;

    SET v_days_late = DATEDIFF(p_return_date, v_due_date);
    IF v_days_late > 0 THEN
        SET v_fine = v_days_late * 0.50;  -- $0.50 per day fine
    END IF;

    UPDATE Loans
    SET return_date = p_return_date, fine = v_fine
    WHERE loan_id = p_loan_id;

    UPDATE Books
    SET available_copies = available_copies + 1
    WHERE book_id = v_book_id;

    SELECT CONCAT('Book returned. Fine: $', v_fine) AS result;
END $$
DELIMITER ;
