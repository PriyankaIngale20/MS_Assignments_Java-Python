import java.io.BufferedReader;
import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.Scanner;

public class Homework7 {

	static String inputFile;
	static String outputFile;
	public int[] idList;
	public static int table[];
	public static ArrayList<Integer[]> IDsequence = new ArrayList<Integer[]>();
	static boolean flag = false;
	static int numOfAct, interval;
	static int[][] data ;
	//public List<Activity> activityList = new ArrayList<>();

	// A activity has activity ID, start time, finish time and value.
	static class Activity {
		
		Activity array[] ;
		public List<Activity> activityList = new ArrayList<>();	
		int activityID, start, finish, value;

		Activity(int activityID, int start, int finish, int value) {
			this.activityID = activityID;
			this.start = start;
			this.finish = finish;
			this.value = value;
		}

		public Activity() {
			// TODO Auto-generated constructor stub
		}
		
		private void add(String[] tempArr) {
			this.activityList.add(new Activity(Integer.parseInt(tempArr[0]), Integer.parseInt(tempArr[1]), Integer.parseInt(tempArr[2]), Integer.parseInt(tempArr[3])));
		}
		
		private List<Activity> getList() {
			return activityList;
		}
	}

//Used to sort job according to finish times
	class JobComparator implements Comparator<Activity> {
		public int compare(Activity a, Activity b) {
			return a.finish < b.finish ? -1 : a.finish == b.finish ? 0 : 1;
		}
	}

	/*
	 * A Binary Search based function to find the latest job (before current job)
	 * that doesn't conflict with current job. "index" is index of the current job.
	 * This function returns -1 if all jobs before index conflict with it. The array
	 * jobs[] is sorted in increasing order of finish time.
	 */
	static public int binarySearch(Activity arr[], int index) {
		// Initialize 'lo' and 'hi' for Binary Search
		int lo = 0, hi = index - 1;

		// Perform binary Search iteratively
		while (lo <= hi) {
			int mid = (lo + hi) / 2;
			if (arr[mid].finish <= arr[index].start) {
				System.out.println("ID : " + arr[mid].activityID); //
				if (arr[mid + 1].finish <= arr[index].start) {
					System.out.println("ID i+1: " + arr[mid + 1].activityID); //
					lo = mid + 1;
				} else
					return mid;
			} else
				hi = mid - 1;
		}

		return -1;
	}

	// The main function that returns the maximum possible
	// profit from given array of jobs
	public static int schedule(Activity arr[]) {
		Homework7 h = new Homework7();
		// Sort jobs according to finish time
		Arrays.sort(arr, h.new JobComparator());
		// print sorted activities
		for (int i = 0; i < arr.length; i++) {
			System.out.println(arr[i].activityID + " " + arr[i].start + " " + arr[i].finish + " " + arr[i].value);
		}

		// Create an array to store solutions of subproblems.
		// table[i] stores the profit for jobs till jobs[i]
		// (including jobs[i])
		int n = arr.length;
		h.table = new int[n];
		// int tbl[] = new int[n];
		h.table[0] = arr[0].value;
		//System.out.println("arr[0] value :" + arr[0].value);
		// tbl[0] = arr[0].value;

		// Fill entries in M[] using recursive property
		for (int i = 1; i < n; i++) {
			List<Integer> Iddisp = new ArrayList<>();
			// Find profit including the current job
			int inclProf = arr[i].value;
			int l = binarySearch(arr, i);
			if (l != -1) {
				inclProf += h.table[l];
				Iddisp.add(arr[i].activityID);
				Iddisp.add(arr[l].activityID);
				// System.out.println("ID i`: "+ arr[l].activityID);
			}
			// Store maximum of including and excluding

			h.table[i] = Math.max(inclProf, h.table[i - 1]);
			if (inclProf >= h.table[i - 1]) {
				Iddisp.add(arr[i].activityID);
				if (inclProf == h.table[i - 1])
					flag = true;
			}
			// System.out.println("ID current: "+ arr[i].activityID);
			//System.out.println("Max table value at i= :" + i + " is :" + h.table[i]);

			//System.out.println("List Max ID: " + Iddisp + "\t");
			Integer[] idd = new Integer[Iddisp.size()];
			Iddisp.toArray(idd);
			Homework7.IDsequence.add(idd);

		} 
		System.out.println("Printing IDsequence object: \n");
		for(int i =0 ; i< Homework7.IDsequence.size(); i++) {
			System.out.print("[");
			for(int j=1; j< Homework7.IDsequence.get(i).length; j++) {
				System.out.print(Homework7.IDsequence.get(i)[j] + "\t");
			}
			System.out.print("] \n");
		}

		return h.table[n - 1];
	}

	public static void main(String[] args) {

		Homework7 h1 = new Homework7();
		
		if (args.length == 0) {
			System.out.println("Input and Output file names are not specified.");
		} else {
			inputFile = args[0];
			outputFile = args[1];
			System.out.println("Input file name is:" + inputFile + " Output file names is :" + outputFile);
		}

		Activity object =new Activity();

		// Open input file and copy its data here// now trying with some data

		try { //
			
			//
			BufferedReader objReader = new BufferedReader(new FileReader(inputFile));
			String line;
			String[] tempArr;
			
			//File f1 = new File(inputFile); // cp /home/wingning/pf2/data0.txt .
			//Scanner scanner = new Scanner(file);
			//List<Long> numbers = new ArrayList<>();
			int count =0;
			
			
			while ((line = objReader.readLine()) != null) {
				tempArr = line.split(" ");
				
				if(count==0) {
				  for(int i=0; i<tempArr.length; i++) {
					  System.out.println(tempArr[i]);
					  if(i==0) {// first is number of activities
						  h1.numOfAct = Integer.parseInt(tempArr[0]);
						  h1.data = new int[h1.numOfAct][];
					  }
					  else if (i==1) // Neglecting space then next is interval
						  h1.interval = Integer.parseInt(tempArr[1]);                       
				  }
			    }else {
			    	System.out.println(tempArr.length);
			    	object.add(tempArr);
			    }
			    count++;
			}
		} catch (IOException e) {
			e.printStackTrace();
		}

		int n = object.getList().size();
		int max = schedule(object.getList().toArray(Activity[]::new));
		Homework7 h2 = new Homework7();
		System.out.println("Max Value of activities: " + max);

		// Create output file and write

		try {
			PrintWriter out = new PrintWriter(outputFile);
			out.println(String.valueOf(max) + "\n");
			out.close();
		} catch (IOException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
		// file.writeString(outputFile, max);

		// for (int i : h2.table)
		// System.out.println("Max arr : " + IDsequence.size());
//		for (int k = 0; k < IDsequence.size(); k++) {
//			System.out.println("Max arr : " + IDsequence.get(k).length);
//		}

	}

}