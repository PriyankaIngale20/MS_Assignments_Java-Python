import java.io.IOException;
import java.sql.*;
import java.util.Scanner;
import java.util.ArrayList;


@SuppressWarnings("unused")
public class MainTeaShop {
//
//    // The instance variables for the class
//    private Connection connection;
//    private Statement statement;
//
//    // The constructor for the class
//    public MainTeaShop() {
//        connection = null;
//        statement = null;
//    }
	public static boolean flag;
	
	public static void main(String[] args) throws SQLException {

		
		  int choice = -1;
		  //String
		  int suppID = -1;
		  flag = false;
		  ArrayList<Integer> sID = new ArrayList<>();
		  
		    // calls constructor
		    DB db = new DB();
		    
		    Scanner scanner = new Scanner(System.in);
	    	//Scanner sc1 = new Scanner(System.in);
	    	
	    	 // Connect to database
	    	try {
				db.connect();
				do {
			    	System.out.println("Choose from following menu operations :"
			    			+ "\n 1. Check Inventory"
			    			+ "\n 2. Add Supplier"
			    			+ "\n 3. Check Employee Performance"
			    			+ "\n 4. Update ITEM"
			    			+ "\n 5. Quit");
			    	Scanner sc1 = new Scanner(System.in);
			    	System.out.println("Enter your choice :");
			    		if(sc1.hasNextInt()) 
				    		choice = sc1.nextInt();

			    	switch (choice){
			    		case 1: // Check Inventory
			    			
			    			ResultSet rS1 = db.queryResult("SELECT id, name FROM Supplier");
			    			System.out.println("Select Supplier ID for Inventory View: \n"
				    				+ "ID  Name");
			    			while(rS1.next()) {
			    				sID.add(rS1.getInt("id"));
			    				System.out.println( rS1.getInt("id") + "  " + rS1.getString("name"));
			    				
			    			}
			    			sID.add(0);
			    			System.out.println( "0 " + " " + "All");
					    	System.out.println("Enter Option :");
					    	if(scanner.hasNextInt()) 
					    		suppID = scanner.nextInt();
					    	// check valid Supplier ID in inserted
					    	for (int sid: sID) {
					    		if (sid != suppID)
										flag = true;}
					    	if  (!flag)
					    		System.out.println("Please enter valid choice :");
					    	db.inventory(suppID);
					    	System.out.println("");
			    		break;
			    		
			    		case 2: // Add Supplier

				    	break;
				    	
			    		case 3: // Check Employee Performance

			    		break; 
			    		
			    		case 4: // Update ITEM

	         			  
				    	break;
				    	
			    		case 5:  // Quit
	                        db.disconnect();
	                        System.out.println("Exiting....");
			    		break;
			    		default:
	                        System.out.println("invalid choice, please enter a valid option");
				    	
			    	}
			    	//sc1.close();
			    	//scanner.close();
			    }while (choice !=5);
				
				
				
			} catch (ClassNotFoundException | SQLException e) {
				e.printStackTrace();
			} 
		    
		    
		  

	}

}
