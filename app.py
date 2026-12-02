from customer import Customer
from order import Order
import pandas as pd
import numpy as np
import json


def main():
    print("                               Welcome to MARK's ONLINE CAFE SHOP                                                         ")
    login_option = input("if this is your first time, Press 1, else press on any other key if you are a returning Customer. ")

    if login_option == "1":

        name = input("Name: ")
        email = input("Email: ")
        password = input("Password: ")

        
        sign_up(name, email, password)

    else:
        name = input("Name: ")
        password = input("password: ")

        login(name, password)
    
def generate_menu():
    data =  [
                ["Jollof Rice","Smoky party-style rice","2500","Rice Dishes",True],
                ["Fried Rice","Rice with veggies and liver","2500","Rice Dishes",True],
                ["Pounded Yam + Egusi","Egusi soup with assorted meat","4500","Swallows & Soups",True],
                ["Amala + Ewedu/Gbegiri","Abula with beef","3800","Swallows & Soups",False],
                ["Pepper Soup(Goat)","Spicy broth with goat meat","3500","Soups & Starters",True],
                ["Suya","Spiced grilled beef skewers","2000","Grills",True],
                ["Moi Moi","Steamed bean pudding","800","Sides",True],
                ["Fried Plantain(Dodo)","Sweet fried plantain","700","Sides",True],
                ["Chapman","Fruity non-alcoholic cocktail","1500","Drinks",True],
                ["Zobo","Chilled hibiscus drink","800","Drinks",True]
            ]        
    return pd.DataFrame(data, columns = ["Item","Description","Price","Category","Available"],index = np.arange(1,len(data)+1))

def place_an_order(name):
    print("You are Welcome to Mark's Kitchen")
    choices = []
    quantities = []
    menu = generate_menu() 
    print("\n", menu)

    while True:
        choice = input(f""" 
                            Prepare  your order by combining numbers 1 - {len(menu)} from the Menu Below: 
                            Enter any alphabet to place your order.
                        """)
        if choice.isdigit():
            if int(choice) not in range(1,len(menu)+1):
                print("Check your index of selection.(You have entered a number that is not on the menu.)")
                continue
            if menu.loc[int(choice),"Available"]:
                while True:
                    quantity = input(f"Quantity of {menu.loc[int(choice),"Item"]}: ")
                    if quantity and quantity.isdigit():
                        quantities.append(int(quantity))
                        break
                choices.append(int(choice))
            else: print(f"{menu.loc[int(choice),"Item"]} is not available at the moment.")
        elif choices:
            order = menu.loc[choices,].drop(["Description","Category","Available"],axis=1)
            order["qty"] = quantities
            order["total"] = order["qty"] * order["Price"].astype("int")
            Order(order.to_dict()).save_orders(name)
            return order
        else:
            print("You haven't made your selections yet.")

def get_order_total(order):
    order["total"] = order["Price"].astype("int") * order["qty"]

    order = order.reset_index(drop=True)
    return order

def save_order(order,user):
    with open("orders.json","r+") as file:
        try:
            orders = json.load(file)
            print(orders)
            file.truncate()
            file.seek(0)
            json.dump(orders.append({"id":number_of_orders(),"data":order}),file,indent = 2)
        except json.decoder.JSONDecodeError:
            json.dump([{"id":0, "name":user, "data":order.to_dict()}],file, indent = 2)

def number_of_orders():
    with open("orders.json") as file:
        return len(json.load(file))

def login(name, password):
   
    if Customer.authenticate_user(name, password):
        order = place_an_order(name)
        print(order)
        # total_per_item = get_order_total(order)
        # # print(total_per_item)
        # save_order(total_per_item, user = name)
        # # total = np.sum(total_per_item["total"])
        

    else:
        print("Your details are Incorrect")
        option = input(
                """ Enter:
                    1: Create a new account.
                    2: Retry logging in.
                    3. Any other key to cancel.
                """)

        match option:
            case "1":
                name = input("Name: ")
                email = input("Email: ")
                password = input("Password: ")
                sign_up(name,email,password)
            case "2":
                name = input("Name: ")
                password = input("Password: ")
                login(name, password)
            case _:
                return

def sign_up(name, email, password):
    name_counter = 0
    email_counter = 0
    while True:
        if name_counter > 0 and email_counter > 0:
            name = input("Name: ")  #unique
            email = input("Email: ")    #unique
        elif name_counter > 0:
            name = input("Name: ")
        elif email_counter > 0:
            email = input("Email: ")

        match authenticate_name_and_email(name, email):
            case 3: 
                print(f' Name: "{name}" already taken ')
                name_counter+=1
                continue

            case 2: 
                print(f' Email: "{email}" already taken ')
                email_counter+=1
                continue
            case 4: 
                if name:
                    register_new_user(name, email, password)
                else: continue
                print(f"Registration Successful.")
                options = input("Press 1 to login and any other key to terminate: ")

                if options == "1":
                    login(name, password)
                    return
                else:
                    return
            case 5:
                # Invalid email
                print("Email doesn't follow pattern e.g word@word.com")
                email_counter+=1
                continue
            case 1:
                print(f"Name:{name} and Email:{email} already taken")
                name_counter += 1
                email_counter += 1
                continue

def authenticate_name_and_email(name,email):
    if Customer.is_param_taken(name,"name") and Customer.is_param_taken(email,"email"):
        return 1  # Name and Email already taken.
    elif Customer.is_param_taken(email,"email"): 
        return 2 # Email already taken 
    elif Customer.is_param_taken(name,"name"):
        return 3 # Name already taken 
    else:
        if Customer.validate_email(email):
            # Both name and email are not taken
            return 4 # Valid Email
        return 5 # Invalid email

def register_new_user(name,email,password):
    while True:
        try:
            Customer(name,email,password).save_customer_to_db()
        except ValueError:
            print("Email doesn't follow pattern (word@word.com)")
            
            continue

        else: break


if __name__ =="__main__":
    main()