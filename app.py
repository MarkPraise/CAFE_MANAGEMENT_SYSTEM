from customer import Customer

def main():
    print("Welcome to MARK's ONLINE CAFE SHOP")
    login_option = int(input("if this is your first time, Press 1, else press on any other key if you are a returning Customer. "))

    name_counter = 0
    email_counter = 0
    while login_option == 1:
        if name_counter == 0 and email_counter == 0:
            name = input("Name: ")  #unique
            email = input("Email: ")    #unique
        elif name_counter > 0:
            name = input("Name: ")
        elif email_counter > 0:
            email = input("Email: ")

        match register_new_user(name,email):
            case 1: 
                print(f" Name: {name} already taken ")
                name_counter+=1
                email_counter = 0
                continue
            case 2: 
                print(f" Email: {email} already taken ")
                email_counter+=1
                name_counter = 0
                continue
            case 3: 
                print(f"Registration Successful.")
                break

def register_new_user(name,email):
    
    if Customer.is_param_taken(name,"name"):
        return 1  # Name already taken.
    if Customer.is_param_taken(email,"email"):
        
        return 2 # Email already taken   
    else:
        password = input("Password: ")
        email_counter = 0
        while True:
            try:
                if email_counter > 0:
                    email = input("Email: ")
                    if not Customer.is_param_taken(email,"email"):
                        Customer(name,email,password).save_customer_to_db()
                    return 3
                else:
                    Customer(name,email,password).save_customer_to_db()
                return 3
            except ValueError:
                print("Email doesn't follow pattern (word@word.com)")
                email_counter+=1


if __name__ =="__main__":
    main()