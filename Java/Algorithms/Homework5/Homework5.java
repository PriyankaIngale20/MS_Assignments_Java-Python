import java.io.File;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.text.DecimalFormat;
import java.text.NumberFormat;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Homework5 {
	static Long[] value;

	/*
	 * This function takes last element as pivot, places the pivot element at its
	 * correct position in sorted array, and places all smaller (smaller than pivot)
	 * to left of pivot and all greater elements to right of pivot
	 */
	int partition(Long[] value, int low, int high) {
		Long pivot = value[high];
		int i = (low - 1); // index of smaller element
		for (int j = low; j < high; j++) {
			// If current element is smaller than or equal to pivot
			if (value[j] <= pivot) {
				i++;
				// swap arr[i] and arr[j]
				Long temp = value[i];
				value[i] = value[j];
				value[j] = temp;
			}
		}
		// swap arr[i+1] and arr[high] (or pivot)
		Long temp = value[i + 1];
		value[i + 1] = value[high];
		value[high] = temp;

		return i + 1;
	}

	/*
	 * The main function that implements QuickSort() arr[] --> Array to be sorted,
	 * low --> Starting index, high --> Ending index
	 */
	void sort(Long[] value, int low, int high) {
		if (low < high) {
			/*
			 * pi is partitioning index, arr[pi] is now at right place
			 */
			int pi = partition(value, low, high);
			// Recursively sort elements before partition and after partition
			sort(value, low, pi - 1);
			sort(value, pi + 1, high);
		}
	}

	public static void main(String[] args) throws IOException {

		try { /* Read numbers from data0.txt file in array list using scanner class 
				and then copy it to long array */
			Scanner scanner = new Scanner(new File("data0.txt"));
			List<Long> numbers = new ArrayList<>();
			while (scanner.hasNextLong())
				numbers.add(scanner.nextLong());
			value = numbers.toArray(new Long[numbers.size() - 1]);
		} catch (FileNotFoundException e) {
			e.printStackTrace();
		}

		int n = value.length; // get the length of array
		Homework5 ob = new Homework5(); // create new object of Homework5 class
		long startTime = System.currentTimeMillis(); // Start calculation sort run time
		
		ob.sort(value, 0, n - 1); // Perform sorting
		
		long endTime = System.currentTimeMillis(); // Stop calculating sort run time
		NumberFormat formatter = new DecimalFormat("#0.00000");
		System.out.print("Execution time is " + formatter.format((endTime - startTime) / 1000d) + " seconds \n\n");
		
		Long count = (long) 0;
		// Test if array sorted correctly
		for (int i = 0; i < n - 1; ++i) {
			if (value[i] <= value[i + 1]) 
				count++;
		}
		if (count == n - 1) 
			System.out.println("Quick Sort successfully sorted " + n + " numbers");
		else 
			System.out.println("Sort Unsuccessful");

	}
}
