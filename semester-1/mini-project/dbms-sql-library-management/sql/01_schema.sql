-- Semester 1 | DBMS & SQL Mini Project
-- Library Management System — Schema

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

CREATE TABLE Authors (
    author_id   INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    nationality VARCHAR(50),
    birth_year  INT
);

CREATE TABLE Categories (
    category_id   INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    description   VARCHAR(200)
);

CREATE TABLE Books (
    book_id           INT AUTO_INCREMENT PRIMARY KEY,
    title             VARCHAR(200) NOT NULL,
    author_id         INT,
    category_id       INT,
    year_published    INT,
    isbn              VARCHAR(20) UNIQUE,
    available_copies  INT DEFAULT 1,
    CONSTRAINT fk_book_author   FOREIGN KEY (author_id)   REFERENCES Authors(author_id),
    CONSTRAINT fk_book_category FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);

CREATE TABLE Members (
    member_id       INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    email           VARCHAR(100) UNIQUE NOT NULL,
    phone           VARCHAR(15),
    join_date       DATE NOT NULL,
    membership_type ENUM('Standard', 'Premium', 'Student') DEFAULT 'Standard'
);

CREATE TABLE Loans (
    loan_id     INT AUTO_INCREMENT PRIMARY KEY,
    book_id     INT NOT NULL,
    member_id   INT NOT NULL,
    loan_date   DATE NOT NULL,
    due_date    DATE NOT NULL,
    return_date DATE,
    fine        DECIMAL(6,2) DEFAULT 0.00,
    CONSTRAINT fk_loan_book   FOREIGN KEY (book_id)   REFERENCES Books(book_id),
    CONSTRAINT fk_loan_member FOREIGN KEY (member_id) REFERENCES Members(member_id)
);

-- Indexes for performance
CREATE INDEX idx_loans_member ON Loans(member_id);
CREATE INDEX idx_loans_book   ON Loans(book_id);
CREATE INDEX idx_books_author ON Books(author_id);
