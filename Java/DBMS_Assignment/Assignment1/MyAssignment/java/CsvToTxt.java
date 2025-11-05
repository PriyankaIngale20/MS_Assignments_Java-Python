import java.io.BufferedReader;
import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;

public class CsvToTxt {

	public CsvToTxt() {
		
			}
	public void csvToTextConverter(String NameOfCsvFile) {
		
		File file = new File(NameOfCsvFile);
		// Use FileReader to red CSV file
		FileReader fileReader = null;
		try {
			fileReader = new FileReader(file);
		} catch (FileNotFoundException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
		// User BufferReader
		BufferedReader bufferReader = new BufferedReader(fileReader,131);
		String line = "";

		String[] tempArr;
		// User FileWriter to write content to text file
		FileWriter writer = null;
		try {
			writer = new FileWriter("output.txt");
		} catch (IOException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
		// Use while loop to check when file contains data
		try {
			while ((line = bufferReader.readLine()) != null) {
				tempArr = line.split(",");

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
				  // Write new record on next line
				  writer.write("\n");	
				}				
				   

		} catch (IOException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
		try {
			writer.close();
		} catch (IOException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
	}

}
