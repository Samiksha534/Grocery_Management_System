
from collections import deque
import time

class Node:

    def __init__(self, code):

        self.code = code
        self.next = None

products = {}
product_codes = set()
orders = deque()
history = []
categories = {
    "Grocery": {}
} 

class LinkedList:

      def __init__(self):

        self.head = None
        self.tail = None

      def append(self, code):

        new_node = Node(code)

        if self.head is None:

            self.head = new_node
            self.tail = new_node

        else:

            self.tail.next = new_node
            self.tail = new_node
      def display(self):

        current = self.head

        while current is not None:

            code = current.code

            product = products.get(code)

            if product is not None:
                print(code, "-", product["name"])

            current = current.next

print("Grocery Shop System Started Successfully")




def add_product():

    print("\n====== ADD NEW PRODUCT ======")

    # Accept product details
    code = input("Enter Product Code: ").strip()
    name = input("Enter Product Name: ").strip()
    quantity_input = input("Enter Quantity: ").strip()
    category = input("Enter Category: ").strip()

    # Validate blank fields
    if not code or not name or not quantity_input or not category:
        print("Error: All fields are required.")
        return

    # Check duplicate product code
    if code in product_codes:
        print("Error: Product code already exists.")
        return

    # Validate quantity
    try:
        quantity = int(quantity_input)

    except ValueError:
        print("Error: Quantity must be an integer.")
        return

    if quantity < 0:
        print("Error: Quantity cannot be negative.")
        return

    # Store product details in dictionary
    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    # Store unique product code in set
    product_codes.add(code)

    # Add product code to its category
    categories["Grocery"].setdefault(category, []).append(code)

    print("\nProduct added successfully!")



def display_products():

    print("\n========== ALL PRODUCTS ==========")

    # Check whether dictionary is empty
    if len(products) == 0:
        print("No products available.")
        return

    # Traverse all dictionary records
    for code, details in products.items():

        name = details["name"]
        quantity = details["quantity"]
        category = details["category"]

        print(code, "|", name, "|", quantity, "|", category)

    # Display total number of products
    print("\nTotal Products:", len(products))



def search_product():

    print("\n====== SEARCH PRODUCT ======")

    # Accept product code
    code = input("Enter Product Code: ").strip()

    # Validate empty input
    if not code:
        print("Error: Product code cannot be empty.")
        return

    # Retrieve product from dictionary
    product = products.get(code)

    # Check whether product exists
    if product is None:
        print("Product not found.")
        return

    # Display product details
    print("\nProduct Found!")

    print("Code:", code)
    print("Name:", product["name"])
    print("Quantity:", product["quantity"])
    print("Category:", product["category"])

    # Store successful search in history
    history.append(code)

    print("\nProduct search recorded in history.")



def add_order():

    print("\n====== ADD CUSTOMER ORDER ======")

    # Accept product code
    code = input("Enter Product Code: ").strip()

    # Validate empty product code
    if not code:
        print("Error: Product code cannot be empty.")
        return

    # Check whether product exists
    product = products.get(code)

    if product is None:
        print("Error: Product does not exist.")
        return

    # Accept order quantity
    quantity_input = input("Enter Order Quantity: ").strip()

    # Validate quantity
    try:
        quantity = int(quantity_input)

    except ValueError:
        print("Error: Quantity must be an integer.")
        return

    # Check positive quantity
    if quantity <= 0:
        print("Error: Order quantity must be positive.")
        return

    # Check available stock
    if quantity > product["quantity"]:
        print("Error: Insufficient stock.")
        print("Available Stock:", product["quantity"])
        return

    # Create order record
    order = {
        "code": code,
        "quantity": quantity
    }

    # Insert order into queue
    orders.append(order)

    print("\nOrder added successfully!")
    print("Product:", product["name"])
    print("Order Quantity:", quantity)
    print("Pending Orders:", len(orders))

def process_order():

    print("\n====== PROCESS CUSTOMER ORDER ======")

    if len(orders) == 0:
        print("No pending orders available.")
        return

    order = orders.popleft()

    code = order["code"]
    quantity = order["quantity"]

    product = products.get(code)

    if product is None:
        print("Product not found. Order cannot be processed.")

    elif quantity <= product["quantity"]:

        product["quantity"] -= quantity

        print("\nOrder Processed Successfully!")
        print("Product:", product["name"])
        print("Quantity Processed:", quantity)
        print("Remaining Stock:", product["quantity"])

    else:
        print("\nOrder could not be fulfilled.")
        print("Available Stock:", product["quantity"])

    print("Pending Orders:", len(orders))


def view_orders():

    print("\n====== PENDING CUSTOMER ORDERS ======")

    if len(orders) == 0:
        print("No pending orders available.")
        return

    for i, order in enumerate(orders, start=1):

        code = order["code"]
        quantity = order["quantity"]

        product = products.get(code)

        print("\nOrder", i)

        if product is not None:
            print("Product:", product["name"])
        else:
            print("Product Code:", code)

        print("Quantity:", quantity)

    print("\nTotal Pending Orders:", len(orders))

def view_history():

    print("\n====== SEARCH HISTORY ======")

    if len(history) == 0:
        print("No search history available.")
        return

    for i, code in enumerate(reversed(history), start=1):

        product = products.get(code)

        if product is not None:
            print(i, ".", code, "-", product["name"])

    print("\nTotal Searches:", len(history))

def previous_product():

    print("\n====== PREVIOUS PRODUCT ======")

    if len(history) < 2:
        print("No previous product available.")
        return

    history.pop()

    previous_code = history[-1]

    product = products.get(previous_code)

    if product is not None:

        print("\nPrevious Product Found!")
        print("Product Code:", previous_code)
        print("Product Name:", product["name"])
        print("Quantity:", product["quantity"])
        print("Category:", product["category"])


def display_linked_list():

    print("\n====== PRODUCT LINKED LIST ======")

    linked_list = LinkedList()

    for code in products:

        linked_list.append(code)

    if linked_list.head is None:
        print("No products available.")
        return

    linked_list.display()


def display_categories():

    print("\n====== PRODUCT CATEGORIES ======")

    if len(categories["Grocery"]) == 0:
        print("No categories available.")
        return

    print("Grocery")

    for category, product_codes_list in categories["Grocery"].items():

        print("  |--", category)

        for code in product_codes_list:

            product = products.get(code)

            if product is not None:
                print("      |--", product["name"], "(", code, ")")

def performance_test():

    print("\n====== PERFORMANCE TEST ======")

    sizes = [100, 1000, 10000]

    for size in sizes:

        test_products = {}

        for i in range(size):

            code = "P" + str(i)

            test_products[code] = {
                "name": "Product" + str(i),
                "quantity": 100
            }

        target_code = "P" + str(size - 1)

        # Dictionary Search
        start_time = time.perf_counter()

        for _ in range(1000):
            test_products.get(target_code)

        dictionary_time = time.perf_counter() - start_time

        # Linear Search
        start_time = time.perf_counter()

        for _ in range(1000):

            for code, product in test_products.items():

                if code == target_code:
                    break

        linear_time = time.perf_counter() - start_time

        print("\nProducts:", size)
        print("Dictionary Search:", dictionary_time, "seconds")
        print("Linear Search:", linear_time, "seconds")


def main_menu():

    while True:

        print("\n========================================")
        print("       GROCERY SHOP MANAGEMENT")
        print("========================================")

        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Add Order")
        print("5. Process Order")
        print("6. Pending Orders")
        print("7. View Search History")
        print("8. Previous Product")
        print("9. Display Linked List")
        print("10. Display Categories")
        print("11. Performance Test")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            display_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            add_order()

        elif choice == "5":
            process_order()

        elif choice == "6":
            view_orders()

        elif choice == "7":
            view_history()

        elif choice == "8":
            previous_product()

        elif choice == "9":
            display_linked_list()

        elif choice == "10":
            display_categories()

        elif choice == "11":
            performance_test()

        elif choice == "12":
            print("Exiting Grocery Shop System...")
            break

        else:
            print("Invalid choice! Please select 1-12.")


main_menu()
