import java.util.Scanner;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileNotFoundException;

/** 
 * KansasTowns takes a text file of town names and populations
 * and displays the towns with the combined total of their populations
 * @author Girum Abiyu
 */
public class KansasTowns {
	public static void main(String[] args) {
		readTownsFile("KansasTownsPop1.txt");
	}
	
	/**
	 * readTownsFile takes a file name and prints the name of the
	 * towns in the file along with their combined populations
	 * 
	 * @param fileName The name of the file to read
	 */
	public static void readTownsFile(String fileName) {
		FileInputStream fileStream = null;
		Scanner fileScanner = null;
		String townNames = "";
		int totalPop = 0;
		
		try {
			// Initialize stream and scanner
			fileStream = new FileInputStream(fileName);
			fileScanner = new Scanner(fileStream);
			
			// Loop through each line of file
			while (fileScanner.hasNextLine()) {
				townNames += fileScanner.next() + " ";
				totalPop += fileScanner.nextInt();
			}
			
			// Output town names and combined total of all town populations
			System.out.printf("The total population of %s"
					+ "is %d", townNames, totalPop);
		}
		catch (FileNotFoundException fileExc) {
			System.out.printf("%s does not exist\n", fileName);
		}
		finally {
			if (fileScanner != null) {
				fileScanner.close();
			}
		}
	}

}
