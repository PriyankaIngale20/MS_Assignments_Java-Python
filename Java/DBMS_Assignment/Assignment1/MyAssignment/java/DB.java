import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.util.Objects;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;

public class DB {
  public static final int DATA_FILE_NUM_RECORDS = 1908;
  public static final int DATA_FILE_RECORD_SIZE = 137;

  private RandomAccessFile randomAccessFileCsv ;
  private RandomAccessFile randomAccessFileDatabase;
  private int numSortedRecords;    // for Data file
  private int numOverflowRecords;  // for overflow file
  private boolean fileAlreadyOpenCsv; 
  private boolean fileAlreadyOpenDatabase; 
  private boolean recordUpdated; 
  FileWriter dataFile, overflowFile;


  

  public DB() {
    this.randomAccessFileCsv = null;
    this.randomAccessFileDatabase = null;
    this.numSortedRecords = 0;
    this.numOverflowRecords = 0;
    this.recordUpdated = false;
    // set file handel to null
    dataFile = null;
    overflowFile = null;
    fileAlreadyOpenDatabase= false;
  }
  

  /**
   * Opens the file in read/write mode
   * 
   * @param filename (e.g., input.txt)
   * @return status true if operation successful
   */
  // Check if csv file is already open
  public boolean isOpenCsv() {
	  
		  return fileAlreadyOpenCsv;  // return   
  }
  
  // Check if data file is already open 
  public boolean isOpenDatabase() {
	  
	  return fileAlreadyOpenDatabase;  // return   
  }
 
  // method for csv file open
  public boolean openCsvFile(String filename) {       
	    // Open respective file in read/write mode
		    try {
		    	 if (isOpenCsv()) {
		    		System.out.println(filename + " is already open");
		    	 }else {
		    		this.randomAccessFileCsv = new RandomAccessFile(filename, "rw");
		    		fileAlreadyOpenCsv = true; 
		    	 }
		    	} catch (FileNotFoundException e) {
		    		System.out.println("Could not open file\n");
		    		e.printStackTrace();
		    		fileAlreadyOpenCsv = false; 
		    	}
		    return fileAlreadyOpenCsv;
   }

  public boolean openDatabaseFile(String filename) {       
	    // Open respective file in read/write mode
		    try {
		    	 if (isOpenDatabase()) {
		    		System.out.println(filename + " is already open");
		    	 }else {
		    		this.randomAccessFileDatabase = new RandomAccessFile(filename, "rw");
		    		fileAlreadyOpenDatabase = true;
		    		System.out.println("Filename: "+ filename + " is successfully opened.");
		    	 }
		    	} catch (FileNotFoundException e) {
		    		System.out.println("Could not open file\n");
		    		e.printStackTrace();
		    		fileAlreadyOpenDatabase = false; 
		    	}
		    return fileAlreadyOpenDatabase;
 }

  public boolean writeRecord(String NameOfCsvFile, String NameOfDataFile) {
	    boolean writeSuccess = false;
		File file = new File(NameOfCsvFile);
		// Use FileReader to red CSV file
		FileReader fileReader = null;
		try {
			fileReader = new FileReader(file);
		} catch (FileNotFoundException e) {
			e.printStackTrace();
		}
		// User BufferReader
		BufferedReader bufferReader = new BufferedReader(fileReader,131);
		String line = "";
		String[] tempArr;
		// User FileWriter to write content to text file
		FileWriter writer = null;
		try {
			writer = new FileWriter(NameOfDataFile);
			while ((line = bufferReader.readLine()) != null) {
				tempArr = line.split(",");
				
				//writer.write(String.format("%05d", this.numSortedRecords)+ " ");  // write record number in data file

				for (int i=0; i<tempArr.length; i++) { 
					//System.out.println(stringLength);
					
					if (i==0) {
						writer.write(tempArr[i]+ " ");		
					} else if (i==1) {
						StringBuilder ar = new StringBuilder(tempArr[i]);
						ar.setLength(24);
						writer.write(ar+ " ");
					} else if (i==2) {
						StringBuilder ar = new StringBuilder(tempArr[i]);
						ar.setLength(19);
						writer.write(ar+ " ");
					} else if (i==3) {
						StringBuilder ar = new StringBuilder(tempArr[i]);
						ar.setLength(77);
						writer.write(ar+ " ");
					}
					}
					this.numSortedRecords++;  // increment the counter for number of sorted records
				  	writer.write("\n");	 // Write new record on next line
				}	
					writeSuccess = true;
					writer.close();
		} catch (IOException e) {
			e.printStackTrace();
					writeSuccess = false;		
		}		
		return writeSuccess; 
  }

  public boolean updateRecord(String id, String state, String city, String name ) {
	  
	  
	  return recordUpdated;
  }
  
  public void displayRecord(String id) {
	  if(fileAlreadyOpenDatabase && numSortedRecords != 0 ) {
		  Record record = new Record();
		  record = findRecord(id);
	      if (Objects.nonNull(record.isEmpty()))
	        System.out.println("Record is : " + record.toString() + "\n\n");
	      else {
	        System.out.println("Could not get Record for :" + id);
	        System.out.println("Record out of range");
	      }
	  } else {
		  System.out.println("Database file is not open or record is empty "
		  		+ "Cannot process this request");
	  }
  }
  
  public Record findRecord(String id) {
	  
	  Record record_R = new Record(); 
	  if (fileAlreadyOpenDatabase == true) {
		 int idRecordNumberData = binarySearch(id);  
		 if (idRecordNumberData != -1) {
			 record_R = readRecord(idRecordNumberData);  // Record exsist in data file
		 } else {
			 // close current data file and open overflow file to check record
			 closeDatabase();
			 openDatabaseFile("colleges_lf.overflow.txt");
			 int idRecordNumberOverflow = binarySearch(id);  
				 if (idRecordNumberOverflow != -1) {
					 	record_R = readRecord(idRecordNumberData);  // Record exsist in overflow file
				 } else {
						 System.out.println("ID do not exsist in current database record, Please check for another ID");
					 }
		 }
	  } else {
		  System.out.println("Database file is not open, Please open database file first");
	  }
	  
   return record_R;
  }
  
  /**
   * Close the database file
   */
  public void closeCsv() {
    try {
      randomAccessFileCsv.close();
      fileAlreadyOpenCsv=false;
    } catch (IOException e) {
      System.out.println("There was an error while attempting to close the database file.\n");
      e.printStackTrace();
    }
  }
  
  public void closeDatabase() {
	    try {
	      randomAccessFileDatabase.close();
	      fileAlreadyOpenDatabase=false;
	    } catch (IOException e) {
	      System.out.println("There was an error while attempting to close the database file.\n");
	      e.printStackTrace();
	    }
	  }


  /**
   * Get record number n (Records numbered from 0 to DATA_FILE_NUM_RECORDS-1)
   * 
   * @param record_num
   * @return values of the fields with the name of the field and
   *         the values read from the record
   */
  public Record readRecord(int record_num) {
    Record record = new Record();
    String[] fields;

    if ((record_num >= 0) && (record_num < this.numSortedRecords)) {
      try {
        randomAccessFileDatabase.seek(0); // return to the top of the file
        randomAccessFileDatabase.skipBytes(record_num * DATA_FILE_RECORD_SIZE);
        // parse record and update fields
        fields = randomAccessFileDatabase.readLine().split("\\W+");
        record.updateFields(fields);
      } catch (IOException e) {
        System.out.println("There was an error while attempting to read a record from teh database file.\n");
        e.printStackTrace();
      }
    }

    return record;
  }

  /**
   * Binary Search by record id
   * 
   * @param id
   * @return Record number (which can then be used by read to
   *         get the fields) or -1 if id not found
   */
  public int binarySearch(String id) {
    int Low = 0;
    int High = numSortedRecords - 1;
    int Middle = 0;
    boolean Found = false;
    Record record;

    while (!Found && (High >= Low)) {
      Middle = (Low + High) / 2;
      record = readRecord(Middle);
      String MiddleId = record.Id;

      // int result = MiddleId[0].compareTo(id); // DOES STRING COMPARE
      int result = Integer.parseInt(MiddleId) - Integer.parseInt(id); // DOES INT COMPARE of MiddleId[0] and id
      if (result == 0)
        Found = true;
      else if (result < 0)
        Low = Middle + 1;
      else
        High = Middle - 1;
    }
    if (Found) {
      return Middle; // the record number of the record
    } else
      return -1;
  }
}
