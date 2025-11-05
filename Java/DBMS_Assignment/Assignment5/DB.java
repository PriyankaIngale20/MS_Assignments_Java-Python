/*
 *  DO:  more $HOME/.my.cnf to see your MySQL username and  password
 *  CHANGE:  MYUSERNAME  and   MYMYSQLPASSWORD  in the main function of
 *  this program to your username and mysql password 
 *  MAKE SURE that you download mysql-connector-java-5.1.40-bin.jar from this assignment description on the class website
 *  COMPILE AND RUN: 
 *  javac *.java
 *  java -cp .:mysql-connector-java-5.1.40-bin.jar jdbc_example
 *  */


import java.sql.*;

public class DB {

    private static final String USER_NAME = "";//"pingale";
    private static final String PASSWORD = "";//"Mahalaxmi_20";
	String Username = "root"; // Change to your own username
    String mysqlPassword = "priyanka"; // Change to your own mysql Password
    
    private Connection connection;
    private Statement statement;

    public DB() {
        connection = null;
        statement = null;
    }

    public void connect() throws SQLException, ClassNotFoundException {
    	
    	// for my PC stettings only
    	Class.forName("com.mysql.cj.jdbc.Driver");
        String url = "jdbc:mysql://localhost:3306/tea_shops";
        System.out.println(url);
        connection = DriverManager.getConnection(url, Username, mysqlPassword);
        statement = connection.createStatement();
        System.out.println("Successfully connected to Database");
    	
    	
     /*   connection = DriverManager.getConnection("jdbc:mysql://localhost/" + USER_NAME +
                "?user=" + USER_NAME + "&password=" + PASSWORD + "&useSSL=false");
        statement = connection.createStatement(); */
    }

    public void disconnect() throws SQLException {
        statement.close();
        connection.close();
    }
    
    public void inventory (int SupplierID) throws SQLException {
    	String query, finalQuery;
    	System.out.println("Option Selected" + SupplierID);
    	if (SupplierID ==0) {  // For all Suppliers
    			query = "SELECT s.id AS SupplierID, s.name AS SupplierName, it.name AS TeaName, it.quantity AS Quantity "
    				+ "FROM Supplier s JOIN Item it ON s.id= it.supplierID "
    				+ "WHERE it.supplierID = s.id";
    			finalQuery = String.format(query);
    	} else { // For Specific Supplier
    			query = "SELECT s.id AS SupplierID, s.name AS SupplierName, it.name AS TeaName, it.quantity AS Quantity "
                    + "FROM Supplier s JOIN Item it ON s.id= it.supplierID "
                    + "WHERE it.supplierID = '%s'";
    			finalQuery = String.format(query, SupplierID);
    	}
        
        ResultSet resultSet = statement.executeQuery(finalQuery);
        ResultSetMetaData metaData = resultSet.getMetaData();
        

        if(!resultSet.next()) {
            System.out.println("No supplier found");
            return;
        }
        //resultSet.previous();
        printHeader(metaData, metaData.getColumnCount());
        printRecords(resultSet, metaData.getColumnCount());
    	  	
    }
    
    // Execute an SQL query passed in as a String parameter
    // and print the resulting relation
    public ResultSet queryResult(String q) {
        try {
            ResultSet resultSet = statement.executeQuery(q);
            System.out.println("---------------------------------");
            System.out.println("Query: \n" + q + "\n\nResult: ");
          //  print(resultSet);
            return resultSet;
        } catch (SQLException e) {
            e.printStackTrace();
            return null;
        }
    }
    
    public void print(ResultSet resultSet) throws SQLException {
        ResultSetMetaData metaData = resultSet.getMetaData();
        int numColumns = metaData.getColumnCount();

        printHeader(metaData, numColumns);
        printRecords(resultSet, numColumns);
    }
    
    public void printHeader(ResultSetMetaData metaData, int numColumns) throws SQLException {
        for (int i = 1; i <= numColumns; i++) {
            if (i > 1)
                System.out.print(",       ");
            System.out.print(metaData.getColumnLabel(i));
        }
        System.out.println();
    }
    
    // Print the attribute values for all tuples in the result
    public void printRecords(ResultSet resultSet, int numColumns) throws SQLException {
        String columnValue;
        while (resultSet.next()) {
            for (int i = 1; i <= numColumns; i++) {
                if (i > 1)
                    System.out.print(",   ");
                columnValue = resultSet.getString(i);
                System.out.print(columnValue);
            }
            System.out.println("");
        }
    }
    
}
