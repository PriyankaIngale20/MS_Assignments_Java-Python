import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.sql.SQLException;

public class Main {
    public static void main(String[] args) {
        String menu = "Enter the following options\n"
                + "Option 1: Supplier by Country\n"
                + "Option 2: Add Supplier\n"
                + "Option 3: Employee Performance\n"
                + "Option 4: Update Item\n"
                + "Option 5: Cancel Sales\n"
                + "Option 6: Quit\n";
        String name, phone, country, coffee, item;
        int totalAvailable, quantity, transId;

        try {
            BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
            JdbcHandler jdbcHandler = new JdbcHandler();
            jdbcHandler.connect();
            boolean quit = false;
            while (!quit) {
                System.out.println(menu);
                String optionString = reader.readLine();
                int option = Integer.parseInt(optionString);
                switch (option) {
                    case 1:
                        System.out.println("Enter supplier country");
                        country = reader.readLine();
                        jdbcHandler.supplierByCountry(country);
                        System.out.println("");
                        break;
                    case 2:
                        System.out.println("Enter Supplier name");
                        name = reader.readLine();
                        System.out.println("Enter Supplier phone number");
                        phone = reader.readLine();
                        System.out.println("Enter Supplier country");
                        country = reader.readLine();
                        System.out.println("Enter coffee name");
                        coffee = reader.readLine();
                        System.out.println("Enter total availability");
                        totalAvailable = Integer.parseInt(reader.readLine());
                        jdbcHandler.addSupplier(coffee, name, phone, country, totalAvailable);
                        System.out.println("");
                        break;
                    case 3:
                        System.out.println("Enter Employee name");
                        name = reader.readLine();
                        jdbcHandler.itemsSoldByEmployee(name);
                        System.out.println("");
                        break;
                    case 4:
                        System.out.println("Enter Item");
                        item = reader.readLine();
                        System.out.println("Enter Quantity");
                        quantity = Integer.parseInt(reader.readLine());
                        jdbcHandler.updateItem(item, quantity);
                        System.out.println("");
                        break;
                    case 5:
                        System.out.println("Enter transaction id");
                        transId = Integer.parseInt(reader.readLine());
                        jdbcHandler.cancelSales(transId);
                        System.out.println("");
                        break;
                    case 6:
                        jdbcHandler.disconnect();
                        quit = true;
                        System.out.println("Exiting....");
                        break;
                    default:
                        System.out.println("Please enter a valid selection");
                }
            }
        } catch (SQLException | IOException e) {
            e.printStackTrace();
        }
    }
}
