"""Shopping Mart - Menu-Driven Retail Billing System (Python)."""

# %% [markdown]
# # Business and Finance - Simple Billing System 
# 
# Shop Billing System
# --Input: Items and prices (use a dictionary)
# --Logic: Apply discount if applicable
# --Output: Display detailed bill with total and GST
# 
# Should include
# 1. Decision-Making Statements - if, elif, else
# 2. Looping - At least one for/while loop
# 3. Functions - Minimum two functions
# 4. Data Structures - Store data in list, tuple, set, dictionary
# 5. String Operations 
# 6. Regular Expressions - Atleast one validation or search
# 7. Input/Output
# 8. Code Documentation - Comments
# 
# Submit the following:
# 1. Python Source Code File (.py)
# 2. Short Report (1–2 pages) containing:
# - Title of the project
# - Objective and brief description
# - Screenshot of output
# - Explanation of Python concepts used

# %% [markdown]
# 1. Items and prices -- dictionary, string operations
# 2. What do they want to buy -- user input
# 3. Add to cart -- add to dictionary
# 4. Add anything else
# 5. If yes, repeat/if no, list items in cart -- while true loop
# 6. Quantity
# 7. Show cart
# 8. Remove any unwanted items 
# 9. Show total 
# 10. Discounts apply to the total -- decision-making statements, function
# 11. Enter email to print receipt -- regex validation, function
# 12. Print the final bill and checkout

# %%
import re #used for regex validation for e-mail

# --Store banner and greeting
print("========== 🛒 WELCOME TO SHOPPING MART ==========\n")

print("Welcome to Shopping Mart. What would you like to buy today?")



# --Showing and printing store inventory
store_inventory = {
    "Groceries": {"Rice": 80, "Wheat Flour": 65, "Sugar": 45, "Salt": 20, "Tur Dal": 120, "Chana Dal": 100,
                  "Cooking Oil": 160, "Ghee": 550, "Tea Powder": 250, "Coffee Powder": 300},
    "Bakery & Snacks": {"Bread": 40, "Biscuits": 30, "Cookies": 60, "Cake": 200, "Chips": 35, "Chocolates": 100,
                        "Noodles": 50, "Pasta": 80},
    "Dairy & Beverages": {"Milk": 60, "Curd": 30, "Butter": 70, "Cheese": 90, "Cold Drink": 40, "Juice": 70,
                          "Ice Cream": 120},
    "Fruits & Vegetables": {"Apple": 100, "Banana": 40, "Orange": 60, "Mango": 120, "Tomato": 30, "Onion": 35,
                            "Potato": 25, "Carrot": 40, "Spinach": 25, "Beans": 50},
    "Personal Care": {"Soap": 35, "Shampoo": 120, "Toothpaste": 80, "Toothbrush": 40, "Hair Oil": 150,
                      "Body Lotion": 200, "Face Wash": 180, "Sanitizer": 90},
    "Household Items": {"Detergent": 150, "Dish Wash": 60, "Phenyl": 80, "Tissue Box": 70, "Mop": 200, "Broom": 100,
                        "Garbage Bag": 50}
} #using a nested dictionary to show item & price pairs in their category

print("\n========== 🏬 AVAILABLE ITEMS IN STORE ==========\n")
for category, items in store_inventory.items():
    print(f"🛒 {category}:")
    print("-" * (len(category) + 5))
    for item, price in items.items():
        print(f"{item:25s} ₹{price:>6.2f}") #prints the category:item-price pairs in a proper format
    print()
print("===============================================")



# --Creating the cart
cart = [] #creating an empty list to hold item name, quantity and price together in a tuple



# --Selecting and adding items
print("What are you searching for today?")
while True:
    add_cart = input("Enter item name or 'end' to finish shopping: ").title() #runs an infinite loop until the customer enters 'end'
    if add_cart.lower() == 'end':
        break #breaks the loop if customer enters 'end'

    # ---Check if item exists
    found = False #initially flags the item as not found (boolean value)
    for category, items in store_inventory.items(): #runs a loop to search through all items in all categories
        if add_cart in items: #if the item is found
            found = True #flags the item as found (boolean variable)
            print("Do you want to add this item to the cart?")
            response = input("Yes or No: ").lower()

            if response == 'yes':
                try:
                    qty = float(input("Enter quantity: "))
                    cart.append((add_cart, qty, items[add_cart]))  #add item name, quantity and price to the list as a tuple
                    print(f"🛒 {add_cart} (x{qty}) added to cart.\n")
                except ValueError:
                    print("❌ Invalid quantity. Please enter a number.\n")
            elif response == 'no':
                print("Okay, continue searching...\n")
            else:
                print("Please enter 'Yes' or 'No'")
            break

    if not found:
        print("❌ Item not available. Please search for something else.\n")



# --Showing items in cart
if cart: #if the cart has items (boolean value)
    print("\n========== 🧺 CURRENT CART ==========\n")
    print(f"{'Item':25s}{'Qty':>10s}{'Price (₹)':>15s}{'Subtotal (₹)':>20s}")
    print("-" * 70)

    for item, qty, price in cart:
        print(f"{item:25s}{qty:>10.2f}{price:>15.2f}{qty * price:>20.2f}") #prints items in cart in a neat format

    print("-" * 70)
    print(f"Total items: {len(cart)}\n")
if not cart: #if the cart does not have anything
    print("\n🛒 Your cart is empty!")



# --Removing unwanted items from cart
while True:  #runs the loop until the customer enters 'end'
    remove_choice = input("Would you like to remove any item from your cart? (yes/no): ").lower()

    if remove_choice == "no":
        break   # the loop breaks as the customer doesn't want to remove anything

    elif remove_choice != "yes":
        print("❌ Please enter yes or no.\n")
        continue  #it asks again
    else:
        item_remove = input("Enter item name to remove or 'end' to stop: ").title()

        if item_remove.lower() == "end":
            break  #exits the process of removing items from cart

        # -- Check if item exists in cart
        found_item = None
        for item in cart:
            if item[0] == item_remove:
                found_item = item
                break

        if not found_item:
            print(f"❌ {item_remove} is not in your cart.\n")
            continue #takes the customer back to asking if they want to remove anything

        item_name, qty_in_cart, price = found_item
        print(f"You have {qty_in_cart} {item_name} in your cart.")

        try:
            remove_qty = float(input("Enter quantity to remove: "))
        except ValueError:
            print("❌ Enter a valid number.\n")
            continue #takes the customer back to asking if they want to remove anything

        if remove_qty >= qty_in_cart:
            cart.remove(found_item)
            print(f"🗑 Removed all {item_name} from your cart.\n")
        else:
            new_qty = qty_in_cart - remove_qty
            cart[cart.index(found_item)] = (item_name, new_qty, price)
            print(f"Updated {item_name} quantity to {new_qty}.\n")



# --Cart after removing unwanted items
if not cart:
    print("\n🛒 Your cart is empty!")
else:
    print("\n========== 🛍️ UPDATED CART ==========\n")
    total = 0

    print(f"{'Item':20s}{'Quantity':>12s}{'Price (₹)':>12s}{'Total (₹)':>12s}")
    print("-" * 60)

    for item, qty, price in cart:
        item_total = qty * price
        total += item_total
        print(f"{item:20s}{qty:>12.2f}{price:>12.2f}{item_total:>12.2f}")

    print("-" * 60)
    print(f"{'Subtotal':>44s} : ₹{total:>10.2f}")



# --Applying discounts
def apply_discount(total_amount): #function/definition to calculate discount
    if total_amount >= 2000:
        discount = 0.20
    elif total_amount >= 1000:
        discount = 0.10
    elif total_amount >= 500:
        discount = 0.05
    else:
        discount = 0.00

    discount_amount = total_amount * discount
    final_total = total_amount - discount_amount

    return discount_amount, final_total



# --Email validation to receive the bill
def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None



# --The function/definition for printing the final bill
def print_bill(cart, subtotal, discount_amount, final_total, email):
    print("\n========== 🧾 FINAL RECEIPT ==========\n")
    print(f"{'Item':20s}{'Qty':>10s}{'Price(₹)':>12s}{'Total(₹)':>12s}")
    print("-" * 60)

    for item, qty, price in cart:
        print(f"{item:20s}{qty:>10.2f}{price:>12.2f}{qty * price:>12.2f}")

    print("-" * 60)
    print(f"{'Subtotal':>44s}: ₹{subtotal:.2f}")
    print(f"{'Discount Applied':>44s}: -₹{discount_amount:.2f}")
    print("-" * 60)
    print(f"{'FINAL TOTAL':>44s}: ₹{final_total:.2f}")
    print("\nReceipt sent to:", email)
    print("\nThank you for shopping with us! 😊")
    print("======================================")



# --Applying discounts, getting the receipt and printing the bill
if cart:
    print("\n📌 Calculating discounts...")
    discount_amount, final_total = apply_discount(total) #calling the apply_bill function to apply discounts
    print(f"\nSubtotal: ₹{total:.2f}")
    print(f"Discount Applied: ₹{discount_amount:.2f}")
    print(f"Amount to Pay: ₹{final_total:.2f}")

    while True:
        email = input("\nEnter your email to receive receipt: ")
        if validate_email(email): #calling the validate_email function to validate email
            print("✅ Email verified.")
            break
        else:
            print("❌ Invalid email! Please enter a valid one (example: name@example.com).")

    print_bill(cart, total, discount_amount, final_total, email) #calling the print_bill function to get the final bill

else:
    print("Your cart is empty. Nothing to checkout.")
