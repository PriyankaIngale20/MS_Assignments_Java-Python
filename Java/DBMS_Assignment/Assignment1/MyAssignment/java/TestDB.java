import java.io.BufferedReader;
import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Objects;
import java.util.Scanner;

//-----------------------------------------------------
// Example code to read from fixed length records (random access file)
//-----------------------------------------------------

public class TestDB {
  static Record record;

  public static void main(String[] args) {
	  
	    // calls constructor
	    DB db = new DB();
	  
	  Scanner scanner = new Scanner(System.in);
	  // User input- csv filename to be read
	  String inputCsvFile;
	  System.out.println("Please enter a .csv filename to be read: ");
	  inputCsvFile = scanner.nextLine();
	  
	  // Use File
	//  CsvToTxt csvToTxt = new CsvToTxt();
	//  csvToTxt.csvToTextConverter(inputCsvFile);
	 // System.out.println("File converted");
  
	 //String inputCsvFile = "colleges-cr.csv";
	 String outputDataFile = "colleges_lf.data.txt";
	 String outputOverflowFile = "colleges_lf.overflow.txt";
	
	 
	 // Created new file- outputDataFile
     File createDataFile = new File(outputDataFile);
     try {
		if (createDataFile.createNewFile()) {
		   System.out.println("File created: " + createDataFile.getName());
		 } else {
		   System.out.println("File already exists");
		 }
	} catch (IOException e) {
		e.printStackTrace();
	}
     
     //      Created new file- outputOverflowFile
     File createOverflowFile = new File(outputOverflowFile);
     try {
		if (createOverflowFile.createNewFile()) {
		   System.out.println("File created: " + createOverflowFile.getName());
		 } else {
		   System.out.println("File already exists.");
		 }
	} catch (IOException e) {
		e.printStackTrace();
	}
     

     
    // User input- prefix of the filename for output 
 	  System.out.println("Please enter the prefix of the Data filename to be opened: ");
 	  outputDataFile = scanner.nextLine();
 	  boolean outputDataFileIsOpen =  db.openDatabaseFile(outputDataFile);
 	  
 	  // User input- prefix of the filename for output
 	  //System.out.println("Please enter the prefix of the Overload filename to be opened: ");
 	 // outputOverflowFile = scanner.nextLine();
 	 //boolean outputOverflowFileIsOpen= db.openOverflowFile(outputOverflowFile);
    
    // opens input and output files
 	// db.openCsvFile(inputCsvFile);
    
 	 boolean newDatabaseCreated = db.writeRecord(inputCsvFile, outputDataFile);
 	// db.closeCsv();
 	db.closeDatabase();
 		 

    System.out
        .println("------------- Testing readRecord ------------");

    // Reads record 0
    // Then prints the values of the 5 fields to the screen with the name of the
    // field and the values read from the record, i.e.,
    // id: 00003 experience: 3 married: no wages: 1.344461678 industry:
    // Business_and_Repair_Service
    
    // Display Record
      db.openDatabaseFile(outputDataFile);
	  System.out.println("Please enter ID for record you want to displayed: ");
	  String SearchId = scanner.nextLine();
	  db.displayRecord(SearchId);
     // Display record completed
      
    
    // Update record
        System.out.println("Please enter Rercord Id for which you want to update record details "
        		+ "Record ID :");
        String Id = scanner.nextLine();
        record = new Record();
        record = db.findRecord(Id);
        if (Objects.nonNull(record.isEmpty())) {
            System.out.println("Record is : " + record.toString() + "\n\n");
            
	        System.out.println("Enter Updated State : ");
	        String State = scanner.nextLine();
	        System.out.println("Enter Updated City : ");
	        String City = scanner.nextLine();
	        System.out.println("Enter Updated Name : ");
	        String Name = scanner.nextLine();
	        boolean statesRecordUpdated = db.updateRecord(Id, State, City, Name);
	        if (statesRecordUpdated == true) {
	      	  System.out.println("Record updated successfully");
	        }else {
	      	  System.out.println("Record not updated successfully");
	        }
        }else {
            System.out.println("Could not get Record for :" + Id);
            System.out.println("Record out of range");
          }
        
    
    
    // Update record completed
    
    
    int record_num = 1;
    record = new Record();
    record = db.readRecord(record_num);
    if (Objects.nonNull(record.isEmpty()))
      System.out.println("RecordNum " + record_num + ": " + record.toString() + "\n\n");
    else {
      System.out.println("Could not get Record " + record_num);
      System.out.println("Record out of range");
    }

    // Reads record 66 (last record)
    record_num = DB.DATA_FILE_NUM_RECORDS - 1;
    record = db.readRecord(record_num);
    if (!record.isEmpty())
      System.out.println("RecordNum " + record_num + ": " + record.toString() + "\n\n");
    else {
      System.out.println("Could not get Record " + record_num);
      System.out.println("Record out of range");
    }

    System.out
        .println("------------- Testing binarySearch ------------");

    // Find record 17
    String ID = "6";
    try {
    	 record_num = db.binarySearch(ID);
    	 if (record_num != -1) {
    		 record = db.readRecord(record_num);
    	      System.out
    	          .println(
    	              "ID " + ID + " found at Record " + record_num + "\nRecordNum " + record_num + ": \n" + record.toString()
    	                  + "\n\n");
    	    } else
    	      System.out.println("ID " + ID + " not found in our records\n\n");
    }catch(NumberFormatException ex) {
    	ex.printStackTrace();
    }
   
    // Find record 0000
    ID = "100654";
    record_num = db.binarySearch(ID);
    if (record_num != -1) {
      record = db.readRecord(record_num);
      System.out
          .println(
              "ID " + ID + " found at Record " + record_num + "\nRecordNum " + record_num + ": \n" + record.toString()
                  + "\n\n");
    } else
      System.out.println("ID " + ID + " not found in our records\n\n");

    // Find record 00113
    ID = "100724";
    record_num = db.binarySearch(ID);
    if (record_num != -1) {
      record = db.readRecord(record_num);
      System.out
          .println(
              "ID " + ID + " found at Record " + record_num + "\nRecordNum " + record_num + ": \n" + record.toString()
                  + "\n\n");
    } else
      System.out.println("ID " + ID + " not found in our records\n\n");

    // Find record 00104
    // Prints error message
    ID = "100830";
    record_num = db.binarySearch(ID);
    if (record_num != -1) {
      record = db.readRecord(record_num);
      System.out
          .println(
              "ID " + ID + " found at Record " + record_num + "\nRecordNum " + record_num + ": \n" + record.toString()
                  + "\n\n");
    } else
      System.out.println("ID " + ID + " not found in our records\n\n");

    // Close database
    db.closeDatabase();
  }

}