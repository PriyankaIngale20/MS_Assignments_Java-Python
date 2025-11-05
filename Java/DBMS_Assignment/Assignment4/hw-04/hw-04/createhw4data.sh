#!/bin/bash
# Remember to do turing$ chmod 755 SampleShellScript.sh
# to make it executable; Since it has your password in it 
# in plain text, PROTECT THE FILE WITH:
#
# chmod 700 SampleShellScript.sh
#
# To run:  turing$ ./SampleShellScript.sh
# Create the textbook example tables in your own database on turing
# Replace the two words beginning with "YOUR" with your own information
# alternate command (password shouldn't be needed)
# mysql -u YOUR_USERNAME -pYOUR_PASSWORD YOUR_USERNAME<<EOFMYSQL
# e.g., mysql -u sgauch sgauch<<EOFMYSQL
mysql -u neha neha<<EOFMYSQL

DROP TABLE IF EXISTS InventoryMgmt;
DROP TABLE IF EXISTS Sales;
DROP TABLE IF EXISTS Employee;
DROP TABLE IF EXISTS Supplier;
DROP TABLE IF EXISTS Item;


CREATE TABLE Supplier (
id int,
name char(50) NOT NULL,
phoneNumber char(25) NOT NULL,
country char(50) NOT NULL,
PRIMARY KEY (id)
);

CREATE TABLE Item (
id int,
name char(50) NOT NULL,
pricePerLb DECIMAL(5,2) NOT NULL,
roastingType char(1),
PRIMARY KEY (id)
);

CREATE TABLE Employee (
id int,
name char(50) NOT NULL,
occupation char(25) NOT NULL,
phoneNumber char(25) NOT NULL,
address char(50) NOT NULL,
PRIMARY KEY (id)
);

CREATE TABLE Sales (
transId int,
itemId int,
discount int NOT NULL,
purchaseDate date NOT NULL,
employeeId int,
status char(15),
quantity int,
PRIMARY KEY (transId),
FOREIGN KEY (itemId) REFERENCES Item(id) ON DELETE RESTRICT,
FOREIGN KEY (employeeId) REFERENCES Employee(id) ON DELETE RESTRICT
);

CREATE TABLE InventoryMgmt (
itemId int,
supplierID int,
totalItemSales int NOT NULL,
totalAvailable int NOT NULL,
PRIMARY KEY (itemId, supplierID),
FOREIGN KEY (itemId) REFERENCES Item(id) ON DELETE RESTRICT,
FOREIGN KEY (supplierID) REFERENCES Supplier(id) ON DELETE RESTRICT
);





INSERT INTO Supplier VALUES (1, 'Kafetos Coffee', 14075698878, 'Guatemala');
INSERT INTO Supplier VALUES (2, 'Golden Bean Trade', 5535988761894, 'Brazil');
INSERT INTO Supplier VALUES (3, 'Port Of Mokha', 9671234567, 'Yemen');
INSERT INTO Supplier VALUES (4, 'Kerchanshe Trading Plc',251113716370, 'Ethiopia');
INSERT INTO Supplier VALUES (5, 'Merdeka Coffee',622187962386, 'Indonesia');
INSERT INTO Supplier VALUES (6, 'Premium Colombian Coffee', 5715087495, 'Colombia');
INSERT INTO Supplier VALUES (7, 'Kyagalanyi Coffee Ltd',256312265251, 'Uganda');
INSERT INTO Supplier VALUES (8, 'Mefraz', 96612345678, 'Saudi Arabia');
INSERT INTO Supplier VALUES (9, 'Reliance Ltd', 67512345678, 'Papua New Guinea');
INSERT INTO Supplier VALUES (10, 'My Roasting Company ', 14790000000, 'USA');



INSERT INTO Item VALUES(1, 'Antigua', 24.4, 'M');
INSERT INTO Item VALUES(2, 'Hambela Kirite', 23, 'M');
INSERT INTO Item VALUES(3, 'Khawlani', 40, 'L');
INSERT INTO Item VALUES(4, 'Mogiana', 25, 'M');
INSERT INTO Item VALUES(5, 'Alwadi', 32, 'L');
INSERT INTO Item VALUES(6, 'Volcanica Supremo', 17.99, 'D');
INSERT INTO Item VALUES(7, 'Png', 21.95, 'M');
INSERT INTO Item VALUES(8, 'Sumatra Gayo', 12.5, 'D');
INSERT INTO Item VALUES(9, 'Arabica', 19.99, 'D');
INSERT INTO Item VALUES(10, 'General Merchandise', 20, NULL);
INSERT INTO Item VALUES(11, 'Sidamo', 23, 'M');
INSERT INTO Item VALUES(12, 'Ghimbi', 20, 'M');
INSERT INTO Item VALUES(13, 'Aldurrar', 25, 'M');


INSERT INTO Employee VALUES(1, 'Alyssa', 'Owner', '479-123-4567', 'Fayetteville');
INSERT INTO Employee VALUES(2, 'Isaiah', 'Manager', '479-456-1237', 'Fayetteville');
INSERT INTO Employee VALUES(3, 'Jack', 'Chief Roaster', '479-000-0000', 'Fayetteville');
INSERT INTO Employee VALUES(4, 'Emily', 'Sales', '479-111-1111', 'Rogers');
INSERT INTO Employee VALUES(5, 'Valeria', 'Coffee Taster', '479-222-2222', 'Rogers');
INSERT INTO Employee VALUES(6, 'Tom', 'Barista', '662-333-3333', 'Tupelo');
INSERT INTO Employee VALUES(7, 'Daniela', 'Barista', '214-000-0000', 'Dallas');
INSERT INTO Employee VALUES(8, 'Stephanie', 'Barista', '479-555-5555', 'Fayetteville');
INSERT INTO Employee VALUES(9, 'Kiara', 'Marketing', '479-666-6666', 'Elkins');
INSERT INTO Employee VALUES(10, 'Jamal', 'Sales', '479-777-7777', 'Fayetteville');

INSERT INTO Sales VALUES(1001, 2, 0, '2021-02-01', 10, 'completed', 10);
INSERT INTO Sales VALUES(1002, 3, 10,'2021-02-05', 4, 'completed', 10);
INSERT INTO Sales VALUES(1003, 6, 15, '2021-02-07', 4, 'completed', 10);
INSERT INTO Sales VALUES(1004, 7, 0, '2021-02-12', 10, 'completed', 10);
INSERT INTO Sales VALUES(1005, 2, 0, '2021-02-12', 10, 'completed', 10);
INSERT INTO Sales VALUES(1006, 1, 10,'2021-02-12', 10, 'completed', 10);
INSERT INTO Sales VALUES(1007, 4, 10,'2021-02-18', 4, 'completed', 10);
INSERT INTO Sales VALUES(1008, 8, 20, '2021-02-20', 4, 'completed', 10);
INSERT INTO Sales VALUES(1009, 5, 10, '2021-02-22', 4, 'completed', 10);
INSERT INTO Sales VALUES(1010, 9, 20, '2021-02-25', 10, 'completed', 10);
INSERT INTO Sales VALUES(1011, 10, 10,'2021-02-28', 4, 'completed', 10);
INSERT INTO Sales VALUES(1012, 1, 10, '2021-02-28', 10, 'completed', 10);
INSERT INTO Sales VALUES(1013, 1, 10, '2021-02-28', 10, 'completed', 10);
INSERT INTO Sales VALUES(1014, 1, 10, '2021-02-28', 4, 'completed', 10);


INSERT INTO InventoryMgmt VALUES(1, 1, 20, 10);
INSERT INTO InventoryMgmt VALUES(2, 4, 29, 35);
INSERT INTO InventoryMgmt VALUES(3, 8, 33, 76);
INSERT INTO InventoryMgmt VALUES(4, 2, 44, 19);
INSERT INTO InventoryMgmt VALUES(5, 3, 25, 44);
INSERT INTO InventoryMgmt VALUES(6, 6, 18, 14);
INSERT INTO InventoryMgmt VALUES(7, 9, 34, 45);
INSERT INTO InventoryMgmt VALUES(8, 5, 27, 36);
INSERT INTO InventoryMgmt VALUES(9, 7, 29, 18);
INSERT INTO InventoryMgmt VALUES(10, 10, 18, 29);
INSERT INTO InventoryMgmt VALUES(11, 4, 52, 17);
INSERT INTO InventoryMgmt VALUES(12, 4, 10, 49);
INSERT INTO InventoryMgmt VALUES(13, 3, 21, 33);

show tables;
EOFMYSQL
