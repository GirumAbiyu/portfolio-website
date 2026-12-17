import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.Flushable;
import java.io.FileNotFoundException;
import java.lang.IndexOutOfBoundsException;
import java.lang.NullPointerException;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Arrays;
import java.util.Scanner;

/**
 * This program creates and performs several operations on a 
 * phone contacts list from a provided comma separated values file 
 * 
 * @author Girum Abiyu
 */
public class PhoneContactsApp {
// declare class variables
	
	private static int MAX_SIZE = 30;
	private static int MAX_FIELDS = 3;

	public static void main(String[] args) throws IOException {
		// declare variables
		Scanner scnr = new Scanner(System.in);
		String contacts[][] = null;
		int contactsSize = 0;
		int choice;
		
		do {
			// display menu
			System.out.println();
			System.out.println("1) read contacts from file");
			System.out.println("2) display contacts");
			System.out.println("3) show number of contacts");
			System.out.println("4) add contact");
			System.out.println("5) delete contact");
			System.out.println("6) sort contacts");
			System.out.println("7) update a contact's information");
			System.out.println("8) write contacts to file");
			System.out.println("\n9) exit\n");
			
			// get input from user
			System.out.print("Choice: ");
			choice = scnr.nextInt();
			System.out.println();
			scnr.nextLine();

			// use switch to call desired methods based on choice
			
			// pay attention to updating variables based on the method
			// for example, when adding a contact, 
			// we will assign the result of the method to the contacts array
			// add one case statement at a time as you write each method
			// test it and make sure it works before moving on to the next one
			try {
				switch(choice) {
				    case 1: 
					    // enter the code for the first option
				    	// Read contacts from file
					    contacts = readContactsFromFile(scnr);
					    contactsSize = countContacts(contacts);
					    break;
				    case 2:
				    	// Display contacts
					    displayContacts(contacts, contactsSize, scnr);
					    break;
				    case 3:
				    	// Count contacts
					    System.out.printf("Count: %d contacts"
							    + "\n", countContacts(contacts));
					    break;
				    case 4:
				    	// Add contact
					    contactsSize = addContact(contacts, contactsSize, scnr);
					    System.out.printf("\nNew contacts size: %d\n",
					    contactsSize);
					    break;
				    case 5:
				    	// Delete contact
				    	contactsSize = deleteContact(contacts, contactsSize, 
				    			scnr);
					    break;
				    case 6:
				    	// Sort contacts
				    	sortContacts(contacts, contactsSize);
					    break;
				    case 7:
				    	// Update contact
				    	updateContact(contacts, contactsSize, scnr);
					    break;
				    case 8:
				    	// Write current contacts to a user-specified file
				    	writeContactsToFile(contacts, contactsSize, scnr);
					    break;
				    case 9:
				    	// Quit program
					    break;
			    }
			}
			catch (NullPointerException objExc) {
				System.out.println("Error: No contacts available "
						+ "(read first)");
			}
			catch(FileNotFoundException fileExc) {
				System.out.printf("Error: %s\n", fileExc.getMessage());
			}
			catch(IOException fileExc) {
				System.out.println("Error: Unable to write to file");
			}

		} while (choice != 9);// finish the while here

	System.out.println("Program ended");

	}
	// start writing methods here
	/**
	 * readContactsFromFile reads a comma separated values file for contacts,
	 * constructs a two dimensional array from the read data, and 
	 * returns the constructed array
	 * 
	 * @param scnr The Scanner object used to read the name of the input file
	 * @throws FileNotFoundException Exception thrown if a specified file is not
	 * found
	 */
	public static String[][] readContactsFromFile(Scanner scnr) 
			throws FileNotFoundException {
		FileInputStream fileInStream = null;
		Scanner fileScanner = null;
		String fileName;
		String[][] returnArr = new String[MAX_SIZE][MAX_FIELDS];
		int actualSize = 0;
		
		// Prompt for name of file to read
		System.out.print("Enter name of file to read: ");
		fileName = scnr.next() + ".txt";
		scnr.nextLine();
		
		// Initialize input stream and scanner
		fileInStream = new FileInputStream(fileName);
		fileScanner = new Scanner(fileInStream);
		
		try {
			while(fileScanner.hasNextLine()) {
				returnArr[actualSize] = fileScanner.nextLine().trim()
						.split(",");
				++actualSize;
		    }
		}
		catch (IndexOutOfBoundsException fileExc) {
			System.out.println("Error: File has too many contacts. "
					+ " Some have been left out from the list.");
		}
		finally {
			if (fileScanner != null) {
				fileScanner.close();
			}
		}
		return returnArr;
	}
	
	/**
	 * displayContacts displays contacts stored in a two-dimensional array
	 * 
	 * @param contacts A two-dimensional string array containing contacts
	 * @param contactsSize The current number of utilized indexes in the 
	 * oversized contacts array
	 * @param scnr The scanner object used to queue the user for displaying 
	 * the next five contacts in the list
	 * @throws NullPointerException The exception thrown if contacts have not 
	 * yet been read in from a file
	 */
	public static void displayContacts(String[][] contacts, int contactsSize, 
			Scanner scnr) 
			throws NullPointerException {
		if (contacts == null) {
			throw new NullPointerException();
		}
		int i;
//		scnr = new Scanner(System.in);
		
		
		// Loop through contacts array and display contacts
		for (i = 0; i < contactsSize; ++i) {
			if (contacts[i][0] != null) {
				if ((i > 1) && (i % 5 == 0)) {
					System.out.print("Enter any key to continue...");
					scnr.nextLine();
				}
				System.out.println("- " + Arrays.toString(contacts[i]));
			}
			else {
				break;
			}
		}
	}
	
	/**
	 * countContacts counts the number of contacts in a given two-dimensional
	 * contacts array
	 * 
	 * @param contacts A two-dimensional string array containing contacts
	 * @throws NullPonterException The exception thrown if contacts have not
	 * yet been read in from a file
	 * @return An integer indicating the number of contacts in the contacts
	 * array
	 */
	public static int countContacts(String[][] contacts) 
			throws NullPointerException{
		int i;
		
		// Count number of contacts
		for (i = 0; i < contacts.length; ++i) {
			if (contacts[i][0] == null) {
				return i;
			}
		}
		return i;
	}
	
	/**
	 * addContact adds contacts to a two-dimensional string array of contacts
	 * 
	 * @param contacts A two-dimensional string array of contacts
	 * @param contactsSize An integer indicating the current number of utilized
	 * indexes in the contacts array
	 * @param scnr The Scanner object used to read in information of the new 
	 * contact
	 * @throws NullPointerException The exception thrown if contacts have not
	 * yet been read in from a file
	 * @return An integer indicating the new number of contacts after the new 
	 * contact is added
	 */
	public static int addContact(String[][] contacts, int contactsSize, 
			Scanner scnr) throws NullPointerException{
		try {
			if (contacts[contactsSize][0] == null) {
				// Assign new first name to available index
				System.out.print("Enter a first name: ");
				contacts[contactsSize][0] = scnr.next();
				
				// Assign new last name to available index
				System.out.print("Enter a last name: ");
				contacts[contactsSize][1] = scnr.next();
				
				// Assign new phone number to new index;
				System.out.print("Enter a phone number (ex. 123-456-7890): ");
				contacts[contactsSize][2] = scnr.next();
				scnr.nextLine();
			}
		}
		catch(IndexOutOfBoundsException indexExc) {
			System.out.println("Error: insufficient space to add contact.");
			return contactsSize;
		}
		return ++contactsSize;
	}
	
	/**
	 * deleteContact deletes a contacts from a two-dimensional string array of 
	 * contacts
	 * 
	 * @param contacts A two-dimensional string array of contacts
	 * @param contactsSize An integer indicating the number of utilized indexes 
	 * in the contacts array
	 * @param scnr The Scanner object used to read the info of the contact to 
	 * delete
	 * @throws NullPointerException The exception thrown if contacts have not yet
	 * been read in from a file
	 * @return An integer indicating the new number of contacts after the 
	 * specified contact is deleted
	 */
	public static int deleteContact(String[][] contacts, int contactsSize, 
			Scanner scnr) throws NullPointerException {
		if (contacts == null) {
			throw new NullPointerException();
		}
		
		String[] replacementArr = new String[3];
		String firstName;
		String lastName;
		int indexToRemove = -1;
		int i;
		
		
		// Prompt for first and last name of contact to remove
		System.out.print("Enter the first name of the contact: ");
		firstName = scnr.next();
		
		System.out.print("Enter the last name of the contact: ");
		lastName = scnr.next();
		scnr.nextLine();
		
		// Loop through contacts to find a match
		for (i = 0; i < contactsSize; ++i) {
			if (contacts[i][0].equals(firstName) && 
					contacts[i][1].equals(lastName)) {
				indexToRemove = i;
				break;
			}
		}
		
		// Shift elements after matching index up by one
		for (i = indexToRemove + 1; i < contactsSize; ++i) {
			contacts[i - 1] = contacts[i];
		}
		
		// Reset the last element
		contacts[contactsSize - 1] = replacementArr;
		
		// Decrement contactsSize
		return --contactsSize;
	}
	
	/**
	 * sortContacts sorts a given two-dimensional string array of contacts 
	 * by second indexes (last names)
	 * 
	 * @param contacts The two-dimensional string array of contacts to sort
	 * @param contactsSize An integer indicating the number of utilized indexes 
	 * in the contacts array
	 * @throws NullPointerException The exception thrown if contacts have not 
	 * yet been read in from a file
	 */
	public static void sortContacts(String [][] contacts, int contactsSize) 
			throws NullPointerException {
		
		if (contacts == null) {
			throw new NullPointerException();
		}
		
		final int CONTACT_TO_MOVE_SIZE = 3;
		String[] temp;
		int i;
		int j;
		
		// Sort contacts using the insertion sort algorithm
		for (i = 1; i < contactsSize; ++i) {
			j = i;
			while (j > 0 && 
					(contacts[j - 1][1]).compareTo(contacts[j][1]) > 0) {
				temp = new String[CONTACT_TO_MOVE_SIZE];
				temp[0] = contacts[j - 1][0];
				temp[1] = contacts[j - 1][1];
				temp[2] = contacts[j - 1][2];
				
				contacts[j - 1] = contacts[j];
				contacts[j] = temp;
				
				--j;
			}
		}
	}
	
	/**
	 * updateContacts updates contacts in a two-dimensional string array of 
	 * contacts
	 * 
	 * @param contacts The two-dimensional string array of contacts to update
	 * @param contactsSize The current number of utilized indexes in the 
	 * contacts array
	 * @param scnr The Scanner object used to read info about the contact to 
	 * update
	 * @throws NullPointerException The exception thrown if contacts have not
	 * yet been read in from a file
	 */
	public static void updateContact(String[][] contacts, int contactsSize,
			Scanner scnr) throws NullPointerException {
		String contactToUpdate;
		String newNumber;
		
//		scnr = new Scanner(System.in);
		
		if (contacts == null) {
			throw new NullPointerException();
		}
		
		// Get name of contact to update
		System.out.print("Enter the contact's name (First Last): ");
		contactToUpdate = scnr.nextLine();
		
		// Get new number of the contact to update
		System.out.print("Enter the contact's new number: ");
		newNumber = scnr.next();
		scnr.nextLine();
		
		// Search and update the contact with the matching name
		for (String[] contact: contacts) {
			if ((contact[0] + " " + contact[1]).equals(contactToUpdate)) {
				contact[2] = newNumber;
				return;
			}
		}
	}
	
	/**
	 * writeContactsToFile writes info in a two-dimensional string array of 
	 * contacts to a specified file
	 * 
	 * @param contacts A two dimensional string array of contacts
	 * @param contactsSize An integer indicating the current number of utilized 
	 * indexes in the contacts array
	 * @param scnr The Scanner object used to read the name of the file to write
	 * to
	 * @throws IOException The exception thrown if the specified file cannot be 
	 * opened to write to
	 * @throws NullPointerException The exception thrown if contacts have not 
	 * yet been read in from a file
	 */
	public static void writeContactsToFile(String[][] contacts, 
			int contactsSize, Scanner scnr) throws IOException, 
	NullPointerException {
		if (contacts == null) {
			throw new NullPointerException();
		}
		
		String fileName;
		FileOutputStream fileOutStream = null;
		PrintWriter fileOut = null;
		int i;
		
		System.out.print("Name of the file to write to: ");
		fileName = scnr.next() + ".txt";
		scnr.nextLine();
		
		// Initialize output stream and scanner
		fileOutStream = new FileOutputStream(fileName);
		fileOut = new PrintWriter(fileOutStream);
		
		System.out.println("Beginning Writing...");
		
		// Write all but the last contact to the specified file
		for (i = 0; i < contactsSize - 1; ++i) {
			fileOut.printf("%s,%s,%s\n", contacts[i][0], 
					contacts[i][1], contacts[i][2]);
		}
		
		// Write last contact to file separately to avoid a new line marker
		fileOut.printf("%s,%s,%s", contacts[i][0], 
				contacts[i][1], contacts[i][2]);
		
		System.out.println("Writing complete");
		
		fileOut.close();
	}
}