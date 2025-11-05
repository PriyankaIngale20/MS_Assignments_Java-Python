import java.io.File;
import java.io.FileNotFoundException;
import java.text.DecimalFormat;
import java.text.NumberFormat;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class RadixSort {
	
	static Long[] value = null;
	
	public static void main(String[] args) {
		
		// using scanner class read numbers from file and store them in long array value	
		try {
			Scanner scanner = new Scanner(new File("data0.txt"));
			List<Long> numbers = new ArrayList<>();
			while (scanner.hasNextLong())
				numbers.add(scanner.nextLong());
			value = numbers.toArray(new Long[numbers.size() - 1]);
		} catch (FileNotFoundException e) {
			e.printStackTrace();
		}
		
		int n= value.length; // get total number of elements in array
		
		long startTime = System.currentTimeMillis(); // Start to calculate sort run time
		Long[] arr = radixSort(value, n); // Call method Radix Sort

		long endTime = System.currentTimeMillis();
		NumberFormat formatter = new DecimalFormat("#0.00000");
		System.out.print("Execution time is " + formatter.format((endTime - startTime) / 1000d) + " seconds \n\n");
		
		// Loop is used to test if all numbers are sorted in assending order or not
		long count = 0;
		for (int i = 0; i < n - 1; i++) {
			if (arr[i] <= arr[i + 1])
				count++;
		}
		if (count == n - 1)
			System.out.println("Radix Sort successfully sorted " + n + " numbers");
		else 
			System.out.println("Sort Unsuccessful");
	}

	private static Long[] radixSort(Long[] arr, int n) {
		/* For 32 bit decimal integer number into a number with base 256 conversion
			number >> 0 & 0xFF is d0 bitshift and do bitwise anding to get digit
			number >> 8 & 0xFF is d1
			number >> 16 & 0xFF is d2
			number >> 24 & 0xFF is d3 */
		// pass d as shifts for digit calculation to countingSort array d=0,8,16,24
		for (int d = 0; d <= 24; d += 8) 
			arr = countingSort(arr, d, n);
		
		return arr;
		
	}

	private static Long[] countingSort(Long[] arr, int d, int n) {
		Long[] output = new Long[n];  // temperary array to store data
		int[] count = new int[256]; // array for counting number of digits
		// count number of times each digit appear
		for (int i = 0; i < n; i++) 
			count[(int) (arr[i] >> d & 0xFF)]++;
		// to store number of digits till that index
		for (int i = 1; i < 256; i++) 
			count[i] = count[i] + count[i - 1];
		// for correct placement of the numbers start sorting from the end digit
		for (int i = n - 1; i >= 0; i--) {
			output[count[(int) (arr[i] >> d & 0xFF)] - 1] = arr[i];
			count[(int) (arr[i] >> d & 0xFF)]--;
		}
		return output;
	}
}
