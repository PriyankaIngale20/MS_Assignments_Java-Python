import java.sql.*;

public class JdbcHandler {
    private static final String USER_NAME = "neha";
    private static final String PASSWORD = "ePhieh2m";
    private Connection connection;
    private Statement statement;

    public JdbcHandler() {
        connection = null;
        statement = null;
    }

    public void connect() throws SQLException {
        connection = DriverManager.getConnection("jdbc:mysql://localhost/" + USER_NAME +
                "?user=" + USER_NAME + "&password=" + PASSWORD + "&useSSL=false");
        statement = connection.createStatement();
    }

    public void disconnect() throws SQLException {
        statement.close();
        connection.close();
    }

    public void supplierByCountry(String country) throws SQLException {
        String query = "select a.id, a.name, a.phoneNumber, b.name, b.roastingType "
                + "from Supplier a, Item b, InventoryMgmt c "
                + "where a.id=c.supplierId and b.id=c.itemId and a.country='%s'";
        String finalQuery = String.format(query, country);
        ResultSet resultSet = statement.executeQuery(finalQuery);
        ResultSetMetaData metaData = resultSet.getMetaData();

        if(!resultSet.next()) {
            System.out.println("No supplier found");
            return;
        }
        resultSet.previous();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());
    }

    public void addSupplier(String item, String name, String phoneNumber, String country, int totalAvailable) throws SQLException {
        // Check if the coffee name is present in Item
        String selectItemQuery = "select * from Item where name='%s'";
        String finalSelectItemQuery = String.format(selectItemQuery, item);
        ResultSet resultSet = statement.executeQuery(finalSelectItemQuery);
        if(!resultSet.next()) {
            System.out.println("Unknown Coffee, Supplier not added");
            return;
        }
        int itemId = resultSet.getInt("id");

        // Get new id from Supplier
        String maxIdQuery = "select max(id) as id from Supplier";
        resultSet = statement.executeQuery(maxIdQuery);
        resultSet.next();
        int maxId = resultSet.getInt("id");
        int supplierId = ++maxId;

        // Insert into Supplier table
        String insertSupplierQuery = "insert into Supplier values(%d, '%s', '%s', '%s')";
        String finalInsertSupplierQuery = String.format(insertSupplierQuery, supplierId, name, phoneNumber, country);
        statement.executeUpdate(finalInsertSupplierQuery);

        // Insert into InventoryMgmt table
        String insertInventoryMgmtQuery = "insert into InventoryMgmt values(%d, %d, %d, %d)";
        String finalInsertInventoryMgmtQuery = String.format(insertInventoryMgmtQuery, itemId, supplierId, 0, totalAvailable);
        statement.executeUpdate(finalInsertInventoryMgmtQuery);

        // Print supplier info
        String query = "select * from Supplier where id=%d";
        String finalQuery = String.format(query, supplierId);
        resultSet = statement.executeQuery(finalQuery);
        ResultSetMetaData metaData = resultSet.getMetaData();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());
    }

    public void itemsSoldByEmployee(String employee) throws SQLException {
        String query = "select c.name, c.roastingType, count(b.employeeId) as totalSales "
                + "from Employee a, Sales b, Item c "
                + "where a.id=b.employeeId and c.id=b.itemId and a.name='%s' "
                + "group by c.name, c.roastingType";

        String finalQuery = String.format(query, employee);

        ResultSet resultSet = statement.executeQuery(finalQuery);
        ResultSetMetaData metaData = resultSet.getMetaData();

        if(!resultSet.next()) {
            System.out.println("No item sold by this employee");
            return;
        }
        resultSet.previous();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());
    }

    public void updateItem(String item, int quantity) throws SQLException {
        // get item from Item table
        String itemIdQuery = "select id from Item where name='%s'";
        String finalItemIdQuery = String.format(itemIdQuery, item);

        ResultSet resultSet = statement.executeQuery(finalItemIdQuery);
        if(!resultSet.next()) {
            System.out.println("This item does not exists in inventory");
            return;
        }
        int itemId = resultSet.getInt("id");

        // get total available from InventoryMgmt table
        String inventoryMgmtQuery = "select * from InventoryMgmt where itemId=%d";
        String finalInventoryMgmtQuery = String.format(inventoryMgmtQuery, itemId);
        resultSet = statement.executeQuery(finalInventoryMgmtQuery);
        resultSet.next();
        int totalItemSales = resultSet.getInt("totalItemSales");

        System.out.println("Before");
        System.out.println("ItemName, TotalItemSales");
        System.out.println(item + ", " + totalItemSales);

        // update InventoryMgmt table
        String updateInventoryMgmtQuery = "update InventoryMgmt set totalItemSales=%d where itemId=%d";
        String finalUpdateInventoryMgmtQuery = String.format(updateInventoryMgmtQuery, totalItemSales+quantity, itemId);
        statement.executeUpdate(finalUpdateInventoryMgmtQuery);

        // get total available from InventoryMgmt table
        finalInventoryMgmtQuery = String.format(inventoryMgmtQuery, itemId);
        resultSet = statement.executeQuery(finalInventoryMgmtQuery);
        resultSet.next();
        totalItemSales = resultSet.getInt("totalItemSales");
        System.out.println("After");
        System.out.println("ItemName, TotalItemSales");
        System.out.println(item + ", " + totalItemSales);
    }

    public void cancelSales(int transId) throws SQLException {
        // Get Sales
        String salesQuery = "select * from Sales where transId=%d";
        String finalSalesQuery = String.format(salesQuery, transId);
        ResultSet resultSet = statement.executeQuery(finalSalesQuery);
        if(!resultSet.next()) {
            System.out.println("Transaction id not present");
            return;
        }
        String status = resultSet.getString("status");
        if("Reversed".equals(status)) {
            System.out.println("Transaction already reversed");
            return;
        }
        int salesQuantity = resultSet.getInt("quantity");
        int itemId = resultSet.getInt("itemId");

        // Update the status to cancelled
        String updateSalesQuery = "update Sales set status='%s' where transId=%d";
        String finalUpdateSalesQuery = String.format(updateSalesQuery, "Reversed", transId);
        statement.executeUpdate(finalUpdateSalesQuery);

        // Get InventoryMgmt
        String inventoryQuery = "select * from InventoryMgmt where itemId=%d";
        String finalInventoryQuery = String.format(inventoryQuery, itemId);
        resultSet = statement.executeQuery(finalInventoryQuery);
        resultSet.next();
        int quantity = resultSet.getInt("totalAvailable");
        int totalItemSales = resultSet.getInt("totalItemSales");
        int finalAvailableQuantity = quantity + salesQuantity;
        int finalTotalItemSales = totalItemSales - salesQuantity;

        // Update InventoryMgmt
        String updateInventoryQuery = "update InventoryMgmt set totalItemSales=%d,totalAvailable=%d where itemId=%d";
        String finalUpdateInventoryQuery = String.format(updateInventoryQuery, finalTotalItemSales, finalAvailableQuantity, itemId);
        statement.executeUpdate(finalUpdateInventoryQuery);

        // Print Sales info
        resultSet = statement.executeQuery(finalSalesQuery);
        ResultSetMetaData metaData = resultSet.getMetaData();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());

        // Print InventoryMgmt info
        resultSet = statement.executeQuery(finalInventoryQuery);
        metaData = resultSet.getMetaData();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());
    }

    public void printHeader(ResultSetMetaData metaData, int numColumns) throws SQLException {
        for (int i = 1; i <= numColumns; i++) {
            if (i > 1)
                System.out.print(",  ");
            System.out.print(metaData.getColumnName(i));
        }
        System.out.println();
    }

    public void printRecords(ResultSet resultSet, int numColumns) throws SQLException {
        String columnValue;
        while (resultSet.next()) {
            for (int i = 1; i <= numColumns; i++) {
                if (i > 1)
                    System.out.print(",  ");
                columnValue = resultSet.getString(i);
                System.out.print(columnValue);
            }
            System.out.println("");
        }
    }
}
