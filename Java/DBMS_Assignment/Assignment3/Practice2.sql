use tea_shops;
SELECT * FROM Sales;

UPDATE Sales 
SET gratuity = 0.15*total , updatedAt = now() WHERE 1 = 1;

SELECT * FROM Sales;

SELECT (SUM(total) - SUM(gratuity)) as TotalSalesIn$ FROM Sales;

SELECT saleID, quantity FROM SaleItems WHERE itemID=21;

SELECT employeeId, saleID, quantity 
FROM Sales s, (SELECT saleID, quantity FROM SaleItems WHERE itemID=21) x 
WHERE s.id = x.saleID ORDER BY employeeId;

SELECT e.name as NameOfEmployee, d.quantity as TotalSaleOfTaroMilkTea
FROM Employee e, (SELECT employeeId, saleID, quantity 
				  FROM Sales s, (SELECT saleID, quantity FROM SaleItems WHERE itemID=21) x 
				  WHERE s.id = x.saleID ORDER BY employeeId) d
WHERE d.employeeId = e.id;

SELECT employeeId, SUM(total) as TotalSalePrice FROM Sales GROUP BY employeeId;



SELECT *
FROM (SELECT employeeId, SUM(total) as TotalSalePrice FROM Sales GROUP BY employeeId) a 
WHERE TotalSalePrice = (SELECT Max(TotalSalePrice) 
						FROM (SELECT employeeId, SUM(total) as TotalSalePrice FROM Sales GROUP BY employeeId) a);

SELECT employeeId, SUM(total) as TotalSalePrice FROM Sales GROUP BY employeeId;


SELECT;

SELECT e.name, SUM(s.total) sum, s.employeeId 
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY  s.employeeId;

select Max(TotalSalePrice) from (SELECT s.employeeId, SUM(s.total) as TotalSalePrice FROM Sales s GROUP BY s.employeeId) 
Join Employee e on s.employeeId= e.id GROUP BY s.employeeId;

SELECT a.name, a.sum as TotalMaxSales
FROM (SELECT e.name, SUM(s.total) sum, s.employeeId 
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY e.name, s.employeeId) a
where a.sum = (SELECT Max(a.sum)
                   FROM Sales s1);
                   
             
             ########## 2
SELECT *, max(a.sum) Total_sum
FROM Employee b, (SELECT e.id, e.name, SUM(s.total) sum
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY e.id, e.name) a where a.id = b.id;
      #Join  Employee e1 on a.employeeId = e1.id;
     #where a.employeeId IN (Select e1.id from);

########### 3
SELECT e.name, SUM(s.total) TotalSaleAmount
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY e.id, e.name having TotalSaleAmount = 
(Select Max(a.sum) from (SELECT e.id, e.name, SUM(s.total) sum
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY e.id, e.name) a);



###### PRiyanka
SELECT b.name, MAX(a.sum)
FROM Employee b, (SELECT e.name, SUM(s.total) sum, s.employeeId 
      FROM Employee e 
      JOIN Sales s ON  s.employeeId= e.id 
      GROUP BY e.name, s.employeeId) a 
      where a.employeeId = b.id;


#GROUP BY e.name;


SELECT DISTINCT
       FIRST_VALUE(employeeId)  OVER (ORDER BY TotalSalePrice DESC, employeeId ASC) AS employeeId,
       FIRST_VALUE(TotalSalePrice) OVER (ORDER BY TotalSalePrice DESC, employeeId ASC) AS SalePrices
FROM   (SELECT employeeId, SUM(total) as TotalSalePrice FROM Sales GROUP BY employeeId) a;