import java.io.File;
import java.io.FileNotFoundException;
import java.io.IOException;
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

	// A activity has activity ID, start time, finish time and value.
	static class Activity {
		int activityID, start, finish, value;

		Activity(int activityID, int start, int finish, int value) {
			this.activityID = activityID;
			this.start = start;
			this.finish = finish;
			this.value = value;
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
		System.out.println("arr[0] value :" + arr[0].value);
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
			System.out.println("Max table value at i= :" + i + " is :" + h.table[i]);

			System.out.println("List Max ID: " + Iddisp + "\t");
			Integer[] idd = new Integer[Iddisp.size()];
			Iddisp.toArray(idd);
			Homework7.IDsequence.add(idd);

		}

		return h.table[n - 1];
	}

	public static void main(String[] args) {

		if (args.length == 0) {
			System.out.println("Input and Output file names are not specified.");
		} else {
			inputFile = args[0];
			outputFile = args[1];
			System.out.println("Input file name is:" + inputFile + " Output file names is :" + outputFile);
		}

		

		// Open input file and copy its data here// now trying with some data

		try { //
			// Create output file
			File file = new File(outputFile);
			file.createNewFile();
			//
			File f1 = new File(inputFile); // cp /home/wingning/pf2/data0.txt .
			Scanner scanner = new Scanner(file);
			List<Long> numbers = new ArrayList<>();
			int count =0;
			while (scanner.nextInt()!= null)) {
				if(count<2) {
					System.out.println("Scanner Data :"+scanner);
				}
			
				count++;
			}
				
				//numbers.add(scanner.nextLong());
				//value = numbers.toArray(new Long[numbers.size() - 1]);
		} catch (IOException e) {
			e.printStackTrace();
		}

		int m = 5;
		int I = 9;
		.
		array[0] = new Activity(1, 1, 8, 7); // 2-4
		array[1] = new Activity(2, 3, 5, 1);
		array[2] = new Activity(3, 0, 6, 2);
		array[3] = new Activity(4, 5, 7, 2);
		array[4] = new Activity(5, 3, 9, 3);
		int n = array.length;
		int max = schedule(array);
		Homework7 h2 = new Homework7();
		System.out.println("Max Value of activities: " + h2.table[4]);

		// for (int i : h2.table)
		System.out.println("Max arr : " + IDsequence.size());
		for (int k = 0; k < IDsequence.size(); k++) {
			System.out.println("Max arr : " + IDsequence.get(k).length);
		}

	}

}