"""
Team: Tues-10

This program consists of seven functions, all of which play a crucial role in operating a warehouse system. From signing up and processing orders to packing the products, this program does it all. It is ready for anything thrown at it, as it has built-in exception handling. We created the output to be as simple yet easy to navigate. Making a smooth experience for all of our customers. Our team had lots of fun creating this, and we overcame many challenges, such as a fun project!

Name: Muhammad Ibrahim
Student #: 400658272
Mac ID: ibram12

Name: Andrew Liu
Student #: 400654355
Mac ID: liu3056

Name: Tomas Hassling
Student #: 400660871
Mac ID: hasslint

Name: Bryce Holman
Student #: 400659733
Mac ID: holmab2

Tues-10, 2025"""

import sys

sys.path.append("../")

from time import sleep
from Common.qarm_interface_wrapper import *

GRIPPER_IMPLEMENTATION = 1
arm = QArmInterface(GRIPPER_IMPLEMENTATION)
scan_barcode = BarcodeScanner.scan_barcode

import random
import time
import bcrypt
GRIP = 130

#Checks to make sure files are reachable
file = open("users.csv", 'r')
file.close()
file = open("orders.csv", 'r')
file.close()
file = open("products.csv", 'r')
file.close()

##Sign Up
def sign_up():
    """
    Name: Muhammad Ibrahim
    Student #: 400658272
    Mac ID: ibram12

    This functions create a warehouse account for the user, it first checks whether
    this user already exists, then asks to set a password matching the criteria.
    Once the user chooses a strong password we encrypt the password and save it
    to users.csv.
    """

    run = True
    print(f"{'='*28}\n\033[33mWelcome to the signup Portal\033[0m\n{'='*28}")
    while True:
        while True:
            try:
                user_id = str(input(("Set userid: ")))
                exists = False
                if len(user_id) < 1 or " " in user_id: # Check user_id is valid input
                    raise Exception
                else:
                    break
            except:
                print("\033[31mInvalid Input!\033[0m")
        file = open("users.csv")         # Check users.csv to see if user already exists
        for line in file:
            user = line.split(',')
            if user_id == user[0]:
                exists = True
        file.close()
        if exists == False:     # Exit out of loop if user doesn't exist
            break
        else:
            print(f"\033[31mUserid Already Exists!\033[0m")
    while run == True:
        while True:
            try:
                password = str(input("Set Password: "))
                if len(password) < 6 or " " in password:# Check is password is valid input
                    raise Exception
                else:
                    break
            except:
                print("\033[31mInvalid Input!\033[0m")
        special_characters = ['!','.', '@', '#','$','%','^','&','*','(',')','_','[]']
        # Check if the any of the letters in password matches the criteria of upper and lower case, digit, and special character
        check_uppercase = any(char.isupper() for char in password)
        check_digit = any(char.isdigit() for char in password)
        check_lowercase = any(char.islower() for char in password)
        check_special = any(char in special_characters for char in password)
        if check_uppercase == True and check_digit == True and check_lowercase == True and check_special == True:
            # using hasing, encrypt the password and store both userid and password in users.csv
            hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt() ).decode('utf-8')
            file = open('users.csv', 'a')
            file.write(user_id + "," + hash)
            file.write('\n')
            run = False
            file.close()
            print(f"\033[32mSign Up Complete!\033[0m")
        else:
            print("\033[31mWeak Password!\033[0m")  # If password doesn't match criteria

##Authenticate
def authenticate():
    """
    Name: Muhammad Ibrahim
    Student #: 400658272
    Mac ID: ibram12

    This function first check whether you have an account or not, if you don't
    the signup function is first called and if you do it asks for user and password,
    it then checks users.csv to see if any userid and password match user's input,
    once it verifies the user, they're returned back to the main function.
    """
    print("Do you have an account?", "1. Yes", "2. No", "3. Quit", sep='\n')
    account = 0
    while account not in [1,2,3]:
        try:
            account = int(input("\033[36mChoice: \033[0m"))  # Check for valid input
            if account not in [1,2,3]:
                raise Exception
        except:
            print("\033[31mInvalid Input!\033[0m")
        if account == 3:
            return
        elif account == 2:
            run = True
            print(f"\033[32mRedirecting you to sign up function!\033[0m")
            # If user doesn't have an account redirect them to signup() function first
            sign_up()
        elif account == 1:
            run = True
    print(f"{'='*34}\n\033[33mWelcome to the authenticate portal\033[0m\n{'='*34}")
    while run == True:
        try:
            userid = str(input("Enter userid: "))
            password = str(input("Enter Password: "))
            # Check if userid or password have correct input type and match certain criteria
            if len(password) < 6 or len(userid) < 1 or " " in userid or " " in password:
                raise Exception
        except:
            print("Invalid input type")
        file = open("users.csv")
        for line in file:
            if line != "\n": # Check each line in users.csv to see if any user id or password match the users input
                user = line.strip().split(',')
                current_user = user[0]
                current_password = user[1]
                if userid == current_user and bcrypt.checkpw(password.encode('utf-8'),current_password.encode('utf-8')):
                    file.close()
                    run = False
                    print(f"\033[32mLogged In!\033[0m")
                    return current_user
        else:
            file.close()
            print(f"\033[31mInvalid Input!\033[0m\n{'-'*35}")

##Complete Order
def complete_order(userid, product_list):
    """
    Name: Andrew Liu
    Student #: 400654355
    Mac ID: liu3056

    This function totals up an order, applies a random discount (5% to 50%),
    calculates the tax, and writes the completed order to orders.csv. It also prints a
    professionally formatted order receipt. It ends with a message telling the user how
    many orders they have made so far.
    """

    # Start accumulators
    subtotal = 0
    i = 0

    # While loop to calculate subtotal
    while i < len(product_list):
        subtotal = subtotal + float(product_list[i][1])
        i = i + 1

    # Random discount (5% to 50%)
    discount_percent = random.randint(5, 50)
    discount_rate = discount_percent / 100
    discount_amount = subtotal * discount_rate

    # Tax = 13%
    tax_rate = 0.13
    tax_amount = (subtotal - discount_amount) * tax_rate

    # Total cost
    total = subtotal - discount_amount + tax_amount

    # Build CSV line
    line = userid + "," + format(total, ".2f")

    j = 0
    while j < len(product_list):
        line = line + "," + product_list[j][0]
        j = j + 1

    # append line to orders.csv
    file = open("orders.csv", "a")
    file.write(line + "\n")
    file.close()

    # Count orders + total spending
    order_count = 0
    total_spent = 0.0

    file = open("orders.csv", "r")
    for row in file:
        parts = row.strip().split(",")
        if parts[0] == userid:
            order_count += 1
            total_spent += float(parts[1])
    file.close()

    # PRINT RECEIPT
    print("="*30)
    print(f"{' '*11}\033[33mRECEIPT\033[0m{' '*12}")
    print("="*30)

    # Find longest product name for alignment
    longest = 0
    for item in product_list:
        if len(item[0]) > longest:
            longest = len(item[0])

    # Print product lines
    k = 0
    while k < len(product_list):
        name = product_list[k][0]
        price = round(float(product_list[k][1]),2)
        print(f"{name}:{' '* (25 - len(name) - len(str(int(price))))}\033[36m${price:.2f}\033[0m")
        #print(f"{name:<{longest}}   ${price:>7.2f}")
        k = k + 1
    #prints final amounts for disocunt, tax and total
    print("="*30)
    print(f"Subtotal: \033[36m{f'${subtotal:.2f}':>20}\033[0m")
    print(f"Discount({discount_percent}%):\033[32m{f'-${discount_amount:.2f}':>{18 - len(str(int(discount_percent)))}}\033[0m")
    print(f"Tax(13%):\033[31m{f'${tax_amount:.2f}':>21}\033[0m")
    print("-"*30)
    print(f"\033[33mTOTAL:{f'${total:.2f}':>24}\033[0m")
    print("="*30)
    print(f"\033[33mYou have placed {order_count} order(s)\033[0m")
    print("="*30)


##Look Up Products
def lookup_products(products):
    """
    Name: Tomas Hassling
    Student #: 400660871
    Mac ID: hasslint

    this function is used to read from the products.csv file and return a list of
    products (with prices) that match a scanned list. Products not found in the
    products.csv file should be skipped with a warning message printed to the console.
    """
    # Convert the string from the barcode scan into a list of the products
    scanned_list = products.lower().strip().split()
    file = open("products.csv", "r")

    csv_data = []
    for line in file:
        csv_data.append(line.strip().split(","))
    file.close()

    found_products = []

    for i in range(len(scanned_list)):
        for j in range(len(csv_data)):
            # Check if the products is products.csv match any products in scanned_list
            if scanned_list[i] == csv_data[j][0].lower():
                # Matched products are added to found_product
                found_products.append(csv_data[j])
                found = True
                break
            else:
                found = False
        # If the product in scanned_list match none of the products in products.csv, print warning to the console
        if found == False:
            print("\033[31mWarning:", scanned_list[i], "not found in products.csv\033[0m")
            # Return the list of found products
    return found_products

##Customer Summary
def customer_summary(userid):
    """
    Name: Bryce Holman
    Student #: 400659733
    Mac ID: holmab2

    Customer summary provides a brief overview of a customers order history. It
    take in the user id and searches for it in the database. Printing out a summary
    of all of the products and quantities they have ordered. There is no return value,
    however there is an output in a professional reciept format.
    """

    file = open("orders.csv")
    total_spent = 0
    total_num_orders = 0
    product_list = [] #stores the different types of products
    amount = [] #stores the amount of each product
    for line in file: #checks every line in the file looking for the given user id
        user_list = line.split(',')
#process
        if user_list[0] == userid:
            user_list = [x.strip() for x in user_list] #if user id matches it will strip all new line characters and get the total spent on that order
            total_num_orders += 1
            total_spent += float(user_list[1])
            for i in range(2): #removes total spent and user id from list
                user_list.pop(0)
            for i in range(len(user_list)):
                product_list.append(user_list[i])
    file.close()
    products = []
    while len(product_list) > 0: #looks at the first value of the list and counts the number of isntances, repeats for all products
        products.append(product_list[0])
        amount.append(product_list.count(product_list[0]))
        product_list = [product for product in product_list if product != product_list[0]] #removes all instances of the product
#print
    line_length = 30
    print(f"\033[37m{'='*line_length}\033[0m")
    print(f"\033[1;33m{' '*7}Customer Summary\033[0m")
    print(f"\033[37m{'='*line_length}\033[0m")
    print(f"\033[1mUser id:\033[32m {userid:>21}\033[0m")
    print(f"\033[37m{'-'*line_length}\033[0m")
    print(f"Total Orders: \033[36m{total_num_orders:>16}\033[0m")
    print(f"Total Spent: \033[36m{f'${total_spent:.2f}':>17}\033[0m")
    print(f"\033[37m{'='*line_length}\033[0m")
    print(f"\033[1;33m{' '*7}Purchase History\033[0m")
    print(f"\033[37m{'='*line_length}\033[0m")
    print(f"\033[1mProduct {'Qty':>22}\033[0m")
    print(f"\033[37m{'-'*line_length}\033[0m")
    for i in range(len(products)): #prints all productrs and quantitites with consistant allignement
        print(f"{products[i]}:{' '* (29 - len(products[i]) - len(str(amount[i])))}\033[36m{amount[i]}\033[0m")
    print(f"\033[37m{'='*line_length}\033[0m")
    print("\033[1;33m   THANK YOU FOR ORDERING!\033[0m")
    print(f"\033[37m{'='*line_length}\033[0m")
    file.close()
    return
    print("Unable to find user id")

##Pack Products
def pack_products(product_list):
    """
    This function controls the Q-Arm robotic arm to physically place products into
    the packing zone based on the scanned list. It accepts the return value from
    the lookup_products function as its parameter. Included with this function are
    a number of helper functions that control the Q Arm.
    """

    print(f"{'='*30}\n\033[33mWe're Preparing Your Order Now\033[0m\n{'='*30}")
    for i in range(len(product_list)):
        print(f"Packing {product_list[i][0]}...")
        if product_list[i][0].lower() == "sponge":
            sponge()
        elif product_list[i][0].lower() == "bottle":
            bottle()
        elif product_list[i][0].lower() == "rook":
            rook()
        elif product_list[i][0].lower() == "d12":
            d12()
        elif product_list[i][0].lower() == "witchhat":
            witchhat()
        elif product_list[i][0].lower() == "bowl":
            bowl()
        print(f"\033[32m{product_list[i][0]} Packed!\033[0m\n{'-'*30}")
def sponge():
    """
    This function goes to pick up the sponge object to put into packing zone.
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(18.5)
    arm.rotate_elbow(-16)
    arm.rotate_shoulder(47)

    arm.rotate_gripper(-GRIP)
    arm.rotate_elbow(-10)
    arm.rotate_shoulder(-20)
    arm.home()
    set_drop_off()

def bottle():
    """
    This function goes to pick up the bottle object to put into packing zone.
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(12)
    arm.rotate_shoulder(45)
    arm.rotate_elbow(-13)

    arm.rotate_gripper(-GRIP)
    arm.rotate_shoulder(-20)
    arm.rotate_elbow(-20)
    arm.home()
    set_drop_off()

def rook():
    """
    This function goes to pick up the rook object to put into packing zone.
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(6)
    arm.rotate_shoulder(45)
    arm.rotate_elbow(-7)

    arm.rotate_gripper(-GRIP)
    arm.rotate_elbow(-10)
    arm.rotate_shoulder(-20)
    arm.home()
    set_drop_off()

def d12():
    """
    This function goes to pick up the 12-sided dice object to put into packing zone.
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(-3)
    arm.rotate_elbow(-13)
    arm.rotate_shoulder(48)


    arm.rotate_gripper(-GRIP)
    arm.rotate_elbow(-10)
    arm.rotate_shoulder(-20)
    arm.home()
    set_drop_off()

def witchhat():
    """
    This function goes to pick up the witchhat object to put into packing zone.
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(-9.8)
    arm.rotate_elbow(-15)
    arm.rotate_shoulder(48.25)
    time.sleep(1)
    arm.rotate_gripper(-GRIP)
    arm.rotate_shoulder(-10)
    arm.rotate_elbow(-5)
    arm.home()
    set_drop_off()

def bowl():
    """
    This function goes to pick up the bowl object to put into packing zone
    """
    arm.home()
    arm.rotate_gripper(GRIP)
    arm.rotate_base(-15.4)
    arm.rotate_elbow(-21)
    arm.rotate_shoulder(52.9)
    time.sleep(.1)
    arm.rotate_gripper(-GRIP)
    arm.rotate_shoulder(-10)
    arm.rotate_gripper(GRIP)

    arm.rotate_shoulder(5)
    time.sleep(.1)
    arm.rotate_gripper(-GRIP)
    arm.rotate_shoulder(-10)
    arm.home()
    set_drop_off()

def set_drop_off():
    """
    This function goes to pick up the object and sends in to packing zone
    """
    arm.rotate_base(-50)
    arm.rotate_elbow(15)
    arm.rotate_shoulder(-10)
    arm.rotate_elbow(15)
    arm.rotate_gripper(GRIP)
    arm.home()

##Main
def main():
    """
    This function runs the entire warehouse ordering system. It begins by welcoming
    the user, then calls authenticate() to log them in and/or sign them up.
    It then allows the user to scan orders with the provided scan_barcode() command.
    It uses lookup_products() to find prices for scanned products, then calls
    pack_products() to load them with the Q-Arm and complete_order() to finalize
    payment and store the order. When the user is finished filling orders, it prints
    the customer_summary().
    """
    authentic = False
    while True:
        if authentic == False:
            print(f"{'='*40}\n\033[33mWelcome to the Warehouse Ordering System\033[0m\n{'='*40}")
            # First authenticate the user
            customer = authenticate()
            authentic = True
            if customer == None:
                break
        # Wait for barcode scan
        print(f"{'='*30}\n\033[33mReady For Order! Scan Barcode!\033[0m\n{'='*30}")
        #products = input()
        products = scan_barcode()
        # Send products to lookup_products to get filtered version for products to pick up
        product_list = lookup_products(products)
        # Ensure list has items in it
        if len(product_list) > 0:
            # Call pack_products for q-arm to pick up products
            pack_products(product_list)
            # Call complete_order to get recipt for the order
            complete_order(customer, product_list)
        else:
            print(f"{'-'*25}\n\033[31mNo items in this order!\033[0m")

        while True:
            # If user wants to order more it scan another barcode
            try:
                # Ensure valid input
                more = int(input(f"Process another order?\n1. Yes\n2. No\n\033[36mChoice: \033[0m"))
                if more not in [1,2]:
                    raise Exception
                else:
                    break
            except:
                print("\033[31mInvalid Input!\033[0m")

        if more != 1:
            # If they don't want to end set authentic = False and end program
            authentic = False
            customer_summary(customer)
            print(f"\033[32mLogged Out!\033[0m")
    print(f"{'='*28}\n\033[33mGoodbye! Have A Great Day!!!\033[0m\n{'='*28}")

main()
arm.end_arm_connection()