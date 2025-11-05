DROP DATABASE tea_shops;

create database tea_shops;
use tea_shops;
show tables;

show global variables like 'PORT';
select version();

CREATE TABLE Supplier (
id int,
name char(50) NOT NULL,
phone char(25) NOT NULL,
email varchar(50) NOT NULL,
PRIMARY KEY (id)
);

CREATE TABLE Item (
id int,
name char(50) NOT NULL,
supplierID int NOT NULL,
quantity int,
unitPrice FLOAT(6) NOT NULL,
PRIMARY KEY (id),
FOREIGN KEY (supplierID) REFERENCES Supplier(id) ON DELETE RESTRICT,
CHECK(quantity>=0)
);

CREATE TABLE Employee (
id int,
name char(50) NOT NULL,
role char(50) NOT NULL,
phone char(25) NOT NULL,
address char(50) NOT NULL,
startDate date NOT NULL,
PRIMARY KEY (id)
);

CREATE TABLE Sales (
id int,
employeeId int NOT NULL,
gratuity FLOAT(6),
total float(6) NOT NULL,
createAt timestamp NOT NULL,
updatedAt date,
PRIMARY KEY (id),
FOREIGN KEY (employeeId) REFERENCES Employee(id) ON DELETE RESTRICT
);

CREATE TABLE SaleItems (
saleID int NOT NULL,
itemID int NOT NULL,
quantity int,
total float(6),
CONSTRAINT saleItem_ID PRIMARY KEY (saleID, itemID),
FOREIGN KEY (saleID) REFERENCES Sales(id) ON DELETE RESTRICT,
FOREIGN KEY (itemID) REFERENCES Item(id) ON DELETE RESTRICT,
CHECK (quantity>=1 AND total>=0)
);

DESC Supplier;
DESC Item;
DESC Employee;
DESC Sales;
DESC SaleItems;

INSERT INTO Supplier VALUES (1, 'Coco Fresh Tea & Juice', '7183532709', 'marketing@cocobubbletea.com');
INSERT INTO Supplier VALUES (3, 'Sharetea', '4052122339', 'service@1992sharetea.com');
INSERT INTO Supplier VALUES (4, 'Boba Guys', '4159672622', 'support@bobaguys.zendesk.com');
INSERT INTO Supplier VALUES (8, 'Kung Fu Tea','8555389888', 'info@kfteausa.com');
INSERT INTO Supplier VALUES (15, 'Fat Straws', '4695472195', 'smile@fatstraws.net');

SELECT * FROM Supplier;

INSERT INTO Item VALUES (2, 'Classic Black Tea', 3, 68, 3.00);
INSERT INTO Item VALUES (3, 'Classic Oolong Tea', 3, 36, 3.00);
INSERT INTO Item VALUES (10, 'Honey Milk Tea', 1, 59, 4.50);
INSERT INTO Item VALUES (11, 'Kung Fu Milk Green Tea', 8, 5, 4.50);
INSERT INTO Item VALUES (15, 'Mango & Passion Fruit Tea', 3, 15, 5.00);
INSERT INTO Item VALUES (20, 'Matcha Milk Tea', 4, 1, 4.00);
INSERT INTO Item VALUES (21, 'Taro Milk Tea', 15, 3, 4.00);

SELECT * FROM Item;

INSERT INTO Employee VALUES (1, 'Alice Atkins', 'Manager', '479-555-0171', '4240 Arlington Ave, Jonesboro', '2021-10-12');
INSERT INTO Employee VALUES (2, 'Albert Bullock', 'Cashier', '479-555-0149', '383 Rosebud Ave, Hatfield', '2021-10-12');
INSERT INTO Employee VALUES (3, 'Juan Scott', 'Cashier', '479-555-0152', '5 Barrington Court, Little Rock', '2021-10-12');
INSERT INTO Employee VALUES (4, 'Christine Jarrett', 'Cashier', '479-555-0110', '1484 Mulberry Avenue, Conway', '2021-10-12');
INSERT INTO Employee VALUES (5, 'Jack', 'Cashier', '479-555-0110', '1484 Mulberry Avenue, Conway', '2021-10-12');

SELECT * FROM Employee;

INSERT INTO Sales (id, employeeId, total, createAt) VALUES (1, 4, 16.50, '2022-01-17 14:01:24');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (2, 4, 4.00, '2022-01-17 14:15:06');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (3, 3, 17.50, '2022-01-17 15:12:40');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (4, 2, 6.00, '2022-01-17 16:47:11');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (5, 1, 7.50, '2022-01-17 16:58:00');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (6, 2, 4.00, '2022-01-17 17:03:33');
INSERT INTO Sales (id, employeeId, total, createAt) VALUES (7, 5, 2.50, '2022-01-17 14:01:24');
Update Sales set total= 20.50 where id=7;

SELECT * FROM Sales;

INSERT INTO SaleItems VALUES (1, 20, 2, 8.00);
INSERT INTO SaleItems VALUES (1, 21, 1, 4.00);
INSERT INTO SaleItems VALUES (1, 11, 1, 4.50);
INSERT INTO SaleItems VALUES (2, 20, 1, 4.00);
INSERT INTO SaleItems VALUES (3, 20, 1, 4.00);
INSERT INTO SaleItems VALUES (3, 21, 1, 4.00);
INSERT INTO SaleItems VALUES (3, 10, 1, 4.50);
INSERT INTO SaleItems VALUES (3, 15, 1, 5.00);
INSERT INTO SaleItems VALUES (4, 2, 1, 3.00);
INSERT INTO SaleItems VALUES (4, 3, 1, 3.00);
INSERT INTO SaleItems VALUES (5, 3, 1, 3.00);
INSERT INTO SaleItems VALUES (5, 10, 1, 4.50);
INSERT INTO SaleItems VALUES (6, 20, 1, 4.00);

SELECT * FROM SaleItems;


SELECT s.name as SupplierName, i.name as TeaName 
FROM Supplier s, Item i, (SELECT SUM(quantity) as msq , itemID FROM SaleItems WHERE itemID = (SELECT itemID FROM (SELECT itemID,  count(*) AS maxmode FROM SaleItems GROUP BY itemID
						 HAVING maxmode = (SELECT max(maxmode) 
						 FROM ( SELECT itemID, count(*) AS maxmode FROM SaleItems GROUP BY itemID))) a)) b 
WHERE s.id = i.supplierID AND i.id = b.itemID ;

###################### 2
SELECT s.name as SupplierName, it.name AS TeaName 
FROM Supplier s JOIN Item it ON s.id= it.supplierID 
WHERE it.id = (SELECT itemID FROM
(SELECT sa.itemID,  sum(sa.quantity) AS maxmode 
FROM SaleItems sa GROUP BY itemID
HAVING maxmode = (SELECT max(sumQty) 
FROM ( SELECT itemID, sum(quantity) AS sumQty FROM SaleItems GROUP BY itemID) si1))si3);


select  * from SaleItems;
UPDATE SaleItems SET quantity = 10 WHERE itemID = 2 AND saleID =4 ;
UPDATE Sales SET updatedAt = now() WHERE 1= 1;

             

SELECT (0.15*total) as Gru FROM Sales;

SELECT * FROM Sales;

SELECT s.name as SupplierName, i.name as TeaName FROM Supplier s, Item i, (SELECT SUM(quantity) as msq , itemID FROM SaleItems WHERE itemID = (SELECT itemID FROM (SELECT itemID,  count(*) AS maxmode FROM SaleItems GROUP BY itemID HAVING count(*) = (SELECT max(maxmode) FROM ( SELECT itemID, count(*) AS maxmode FROM SaleItems GROUP BY itemID) itemmode)) a)) b WHERE s.id = i.supplierID AND i.id = b.itemID;

#########################################################
## Queries for Homework4 ##
#########################################################
INSERT into ITEM values (22, 'Classic Boba Tea', 1, 5, 15.50);
SELECT * FROM Item;
SELECT * FROM Item where id = 22;
SELECT id, name FROM Supplier;

# to get inventory of all suppliers #1
SELECT s.id as SupplierID, s.name as SupplierName, it.name AS TeaName, it.quantity AS Quantity 
FROM Supplier s JOIN Item it ON s.id= it.supplierID 
WHERE s.id = it.supplierID group by SupplierName, Tea;

# option 0 final query
SELECT s.id AS SupplierID, s.name AS SupplierName, it.name AS TeaName, it.quantity AS Quantity 
FROM Supplier s JOIN Item it ON s.id= it.supplierID 
WHERE it.supplierID = s.id;

# option suppID final query
SELECT s.id AS SupplierID, s.name AS SupplierName, it.name AS TeaName, it.quantity AS Quantity 
FROM Supplier s JOIN Item it ON s.id= it.supplierID  
WHERE it.supplierID = '3';
