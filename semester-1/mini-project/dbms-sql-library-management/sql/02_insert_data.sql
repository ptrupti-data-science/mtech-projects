-- Semester 1 | DBMS & SQL Mini Project
-- Library Management System — Sample Data

USE library_db;

INSERT INTO Authors (name, nationality, birth_year) VALUES
('George Orwell',       'British',   1903),
('J.K. Rowling',        'British',   1965),
('Yuval Noah Harari',   'Israeli',   1976),
('Dan Brown',           'American',  1964),
('Agatha Christie',     'British',   1890),
('Paulo Coelho',        'Brazilian', 1947),
('Malcolm Gladwell',    'Canadian',  1963),
('Nassim Taleb',        'Lebanese',  1960);

INSERT INTO Categories (category_name, description) VALUES
('Fiction',         'Narrative literary works'),
('Non-Fiction',     'Factual and informational works'),
('Mystery',         'Crime and detective stories'),
('Science',         'Scientific and research publications'),
('Self-Help',       'Personal development books'),
('History',         'Historical accounts and analysis');

INSERT INTO Books (title, author_id, category_id, year_published, isbn, available_copies) VALUES
('1984',                          1, 1, 1949, '978-0451524935', 3),
('Animal Farm',                   1, 1, 1945, '978-0451526342', 2),
('Harry Potter and the Sorcerer', 2, 1, 1997, '978-0439708180', 5),
('Sapiens',                       3, 2, 2011, '978-0062316097', 4),
('The Da Vinci Code',             4, 3, 2003, '978-0307474278', 3),
('Murder on the Orient Express',  5, 3, 1934, '978-0062073501', 2),
('The Alchemist',                 6, 5, 1988, '978-0062315007', 6),
('Outliers',                      7, 2, 2008, '978-0316017930', 3),
('The Black Swan',                8, 2, 2007, '978-0812973815', 2),
('Homo Deus',                     3, 2, 2015, '978-0062464316', 3);

INSERT INTO Members (name, email, phone, join_date, membership_type) VALUES
('Member A',  'member_a@email.com',  '9000000001', '2023-01-10', 'Premium'),
('Member B',  'member_b@email.com',  '9000000002', '2023-03-15', 'Standard'),
('Member C',  'member_c@email.com',  '9000000003', '2023-06-20', 'Student'),
('Member D',  'member_d@email.com',  '9000000004', '2023-08-05', 'Standard'),
('Member E',  'member_e@email.com',  '9000000005', '2024-01-12', 'Premium'),
('Member F',  'member_f@email.com',  '9000000006', '2024-02-28', 'Student');

INSERT INTO Loans (book_id, member_id, loan_date, due_date, return_date, fine) VALUES
(1,  1, '2024-01-05', '2024-01-19', '2024-01-18', 0.00),
(3,  2, '2024-01-10', '2024-01-24', '2024-01-30', 3.00),
(4,  3, '2024-02-01', '2024-02-15', '2024-02-15', 0.00),
(7,  4, '2024-02-10', '2024-02-24', NULL,          0.00),
(5,  1, '2024-03-01', '2024-03-15', '2024-03-20', 2.50),
(2,  5, '2024-03-05', '2024-03-19', '2024-03-19', 0.00),
(9,  6, '2024-04-01', '2024-04-15', NULL,          0.00),
(6,  2, '2024-04-10', '2024-04-24', '2024-04-22', 0.00),
(8,  3, '2024-05-01', '2024-05-15', NULL,          0.00),
(10, 4, '2024-05-10', '2024-05-24', '2024-06-01', 4.00);
