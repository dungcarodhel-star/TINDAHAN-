
import json
import os
import time

stock = "stock.json"

RESET = "\033[0m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BLUE = "\033[34m"
BROWN = "\033[38;2;150;75;0m"


# LOAD JSON FILE
def load_product():
    if not os.path.exists(stock) or os.path.getsize(stock) == 0:
        return []

    try:
        #READ THE FILE
        with open(stock, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print(RED + "Error: Reading inventory file." + RESET)
        return []

# SAVE JSON FILE
def save(arr_stocker):
    try:
        arr_stocker.sort(key=lambda product: product["Name"].lower())

        #WRITE TO THE FILE
        with open(stock, "w") as file:
            json.dump(arr_stocker, file, indent=4)

    except (OSError, TypeError, KeyError):
        print(RED + "Error: It does not saved." + RESET)

# ADD PRODUCT METHOD
def add_product():
    arr_stocker = load_product()

    while True:
        try:
            # CHECK PRODUCT NAME
            while True:
                product_name = input("\nEnter product name: ").strip()

                if not product_name:
                    print(RED + "Error: Product Name cannot be empty." + RESET)
                else:
                    break

            #CHECK IF NONE
            existing_product = None

            for product in arr_stocker:
                if product["Name"].lower() == product_name.lower():
                    existing_product = product
                    break

            if existing_product:
                print(
                    f"\nYour Product '{GREEN}{existing_product['Name']}{RESET}' "
                    "already exists! Updating current stock...\n"
                )

            # INPUT PRICE
            while True:
                input_price = input(
                    f"Enter your {product_name} price: "
                )

                if not input_price.strip():
                    print(RED + "Error: Price cannot be empty." + RESET)
                    continue

                product_price = int(input_price)

                if product_price < 0:
                    print(RED + "Error: Price cannot be negative." + RESET)
                else:
                    break

            # INPUT QUANTITY
            while True:
                input_quantity = input(
                    f"Enter your {product_name} quantity: "
                )

                if not input_quantity.strip():
                    print(RED + "Error: Quantity cannot be empty." + RESET)
                    continue

                product_quantity = int(input_quantity)

                if product_quantity < 0:
                    print(RED + "Error: Quantity cannot be negative." + RESET)
                else:
                    break

            # UPDATE EXISTING PRODUCT
            if existing_product:
                existing_product["Quantity"] += product_quantity
                existing_product["Price"] = product_price

                print(GREEN + "Stock updated successfully!" + RESET)

            # ADD NEW PRODUCT
            else:
                item_stocker = {
                    "Name": product_name,
                    "Price": product_price,
                    "Quantity": product_quantity
                }

                arr_stocker.append(item_stocker)

                print(
                    GREEN +
                    "Product successfully added to inventory."
                    + RESET
                )

            save(arr_stocker)

            restock = input(
                "Do you want to add new or restock another product (Y/N): "
            )

            if restock.upper() != "Y":
                break

        except ValueError:
            print(RED + "Error: Please input a number." + RESET)


# VIEW PRODUCT METHOD
def view_product():
    arr_stocker = load_product()

    if not arr_stocker:
        print(RED + "\nError: No products found!\n" + RESET)
        return

    print(BROWN + "==========================================" + RESET)
    print("|" + GREEN + "             TINDAHAN PRODUCT            " + RESET + "|")
    print(BROWN + "==========================================" + RESET)

    print(
        "|" + BLUE + " PRODUCT     " + RESET +
        "| " + YELLOW + "PRICE     " + RESET +
        "| " + YELLOW + "QUANTITY     " + RESET + "|"
    )

    print(BROWN + "==========================================" + RESET)

    for product in arr_stocker:
        if product["Quantity"] == 0:
            print(
                f"| {RED}{product['Name']}{RESET} | "
                f"{product['Price']} pesos | "
                f"{RED}OUT OF STOCK!{RESET} |"
            )

        else:
            print(
                f"| {BLUE}{product['Name']}{RESET} | "
                f"{product['Price']}{YELLOW} pesos{RESET} | "
                f"{product['Quantity']}{YELLOW} pcs{RESET} |"
            )

        print("==========================================")

    print()


# BUY PRODUCT METHOD
def buy_product():
    arr_stocker = load_product()

    if not arr_stocker:
        print(RED + "\nError: Inventory is currently empty.\n" + RESET)
        return

    total_sale = 0
    receipt = ""

    while True:
        buy_name = input("Product Name: ").strip()

        target_found = None

        # SEARCH PRODUCT
        for product in arr_stocker:
            if product["Name"].lower() == buy_name.lower():
                target_found = product
                break

        if target_found is None:
            print(
                RED +
                f"\nError: Product '{buy_name}' does not exist "
                "in our inventory.\n"
                + RESET
            )
            return

        current_stock = target_found["Quantity"]
        current_price = target_found["Price"]

        # CHECK STOCK
        if current_stock == 0:
            print(
                RED + "\nProduct is Unavailable!" + RESET +
                f" (Current Stock: {current_stock} pcs)\n"
            )
            break

        print(
            GREEN + "Product Available!" + RESET +
            f" (Price: {YELLOW}{current_price}{RESET} pesos)" +
            f" (Available: {BLUE}{current_stock}{RESET} pcs)"
        )

        print(f"How many {target_found['Name']} to buy?")

        # INPUT QUANTITY
        try:
            quantity_requested = int(
                input(f"How many {buy_name}: ")
            )

            if quantity_requested < 0:
                print(RED + "\nError: Cannot be negative.\n" + RESET)
                break

            if quantity_requested == 0:
                print(RED + "\nError: Quantity must be greater than zero.\n" + RESET)
                continue

            if quantity_requested > current_stock:
                print(
                    RED +
                    "\nError: Cannot be more than its current stock.\n"
                    + RESET
                )
                continue

        except ValueError:
            print(
                RED +
                "\nError: Please enter a valid number for quantity.\n"
                + RESET
            )
            return

        # UPDATE STOCK
        new_stock = current_stock - quantity_requested
        target_found["Quantity"] = new_stock

        # CALCULATE SUBTOTAL
        sub_total = current_price * quantity_requested
        total_sale += sub_total

        # ADD TO RECEIPT
        receipt += (
            f"{BLUE}{buy_name}{RESET}            "
            f"{sub_total}{YELLOW} pesos{RESET}\n"
            f"{GREEN}{quantity_requested}x {RESET}"
            f"{current_price}{YELLOW} pesos\n{RESET}"
        )

        # BUY AGAIN
        again = input("Buy again? (Y/N): ")

        if again.upper() == "N":

            save(arr_stocker)

            # PRINT RECEIPT
            print()
            print(
                "\n========== " +
                BROWN + "YOUR RECEIPT" + RESET +
                " ==========\n"
            )

            print(receipt)
            print("..................................")

            print(
                f"\nTOTAL SALE      {total_sale}"
                f"{YELLOW} pesos\n{RESET}"
            )

            print(".................................")
            print()

            break

        elif again.upper() != "Y":
            print(
                RED +
                "Transaction failed: Transaction cancelled. "
                "Please enter Y or N."
                + RESET
            )
            break


# DELETE PRODUCT METHOD

def delete_product():
    arr_stocker = load_product()

    if not arr_stocker:
        print(RED + "\nError: Inventory is currently empty.\n" + RESET)
        pass

    while True:
        print("\nRemove Specific " + YELLOW + "(1)" + RESET)
        print("Remove All " + YELLOW + "(2)" + RESET)
        print("Back to Main Menu " + YELLOW + "(3)" + RESET)

        try:
            choice = int(input("Choice: "))

            # BACK TO MAIN MENU
            if choice == 3:
                print(GREEN + "\nReturning to Main Menu...\n" + RESET)
                break

            # REMOVE ALL PRODUCTS
            elif choice == 2:
                if not arr_stocker:
                    print(RED + "Inventory is already empty." + RESET)
                    continue

                confirm = input("Are you sure you want to remove all products? (Y/N): ")

                if confirm.upper() == "Y":
                    arr_stocker.clear()
                    save(arr_stocker)
                    print(GREEN + "\nAll products removed successfully.\n" + RESET)
                else:
                    print(YELLOW + "Removal cancelled." + RESET)

            # REMOVE SPECIFIC PRODUCT
            elif choice == 1:
                if not arr_stocker:
                    print(RED + "Inventory is currently empty." + RESET)
                    continue

                remove_name = input(
                    "Enter Product Name to remove: "
                ).strip()

                found_removed = False

                for i in range(len(arr_stocker)):
                    product = arr_stocker[i]

                    if product["Name"].lower() == remove_name.lower():

                        removed_product = arr_stocker.pop(i)
                        found_removed = True

                        print(
                            GREEN +
                            f"Product '{removed_product['Name']}' "
                            "removed successfully."
                            + RESET
                        )

                        save(arr_stocker)
                        break

                if not found_removed:
                    print(
                        RED +
                        f"\nError: Product '{remove_name}' not found.\n"
                        + RESET
                    )
                    continue

            # INVALID CHOICE
            else:
                print(
                    RED +
                    "\nError: Please enter a valid number (1, 2, or 3).\n"
                    + RESET
                )
                continue

            # ASK IF USER WANTS TO REMOVE ANOTHER PRODUCT
            remove_prd = input(
                "\nDo you want to remove another product? (Y/N): "
            )

            if remove_prd.upper() != "Y":
                break

        except ValueError:
            print(RED + "Error: Invalid choice." + RESET)



# MAIN MENU
def main():
    while True:
        try:
            print(RED + "               ======" + RESET)
            print(RED + "            ===========" + RESET)
            print(RED + "        ====================" + RESET)
            print(RED + "    ===========================" + RESET)
            print(BROWN + "===================================" + RESET)

            print(
                BLUE + "||" + RESET +
                GREEN + "         Sari Sari Store" + RESET +
                BLUE + "        ||" + RESET
            )

            print(BROWN + "====================================" + RESET)

            print(
                BLUE + "|| " + RESET +
                "  Add Product " + YELLOW + "(1)" + RESET +
                BLUE + "             ||" + RESET
            )

            print(
                BLUE + "|| " + RESET +
                "  View Product " + YELLOW + "(2)" + RESET +
                BLUE + "             ||" + RESET
            )

            print(
                BLUE + "|| " + RESET +
                "  Buy Product " + YELLOW + "(3)" + RESET +
                BLUE + "              ||" + RESET
            )

            print(
                BLUE + "|| " + RESET +
                "  Delete Product " + YELLOW + "(4)" + RESET +
                BLUE + "           ||" + RESET
            )

            print(BROWN + "====================================" + RESET)

            print(
                BLUE + "|| " + RESET +
                "  Exit " + RED + "[5]" + RESET +
                BLUE + "                     ||" + RESET
            )

            print(BROWN + "====================================" + RESET)

            choice = int(input("Select an option: "))

            if choice < 0:
                print(
                    RED +
                    "Error: Do not input negative numbers."
                    + RESET
                )
                continue

            if choice == 1:
                add_product()

            elif choice == 2:
                view_product()

            elif choice == 3:
                buy_product()

            elif choice == 4:
                delete_product()

            elif choice == 5:
                print("Shutting down", end="", flush=True)

                for i in range(3):
                    time.sleep(1)
                    print(".", end="", flush=True)

                print(BROWN + "\nSystem Closed." + RESET)
                print(GREEN + "Salamat po!" + RESET)
                break

            else:
                print(
                    RED +
                    "\nError: Please input 1 to 5 only\n"
                    + RESET
                )

        except ValueError:
            print(
                RED +
                "\nError: Please input a whole number.\n"
                + RESET
            )


# PROGRAM START
if __name__ == "__main__":
    main()
