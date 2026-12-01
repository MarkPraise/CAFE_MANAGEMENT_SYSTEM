from customer import Customer

def main():
    print("Welcome to MARK's ONLINE CAFE SHOP")
    login_option = input("if this is your first time, Press 1, else press on any other key if you are a returning Customer. ")

    name_counter = 0
    email_counter = 0
    if login_option == "1":

        name = input("Name: ")
        email = input("Email: ")
        password = input("Password: ")

        
        sign_up(name, email, password)

    else:
        print("You are Welcome!")

        print("Log in")
        name = input("Name: ")
        password = input("Password: ")

        # login(name,password)

        if Customer.authenticate_user(name,password):
            print("is eligible")
        else:
            option = input("Enter 1 to sign Up, or any other key to cancel")

            match option:
                case "1":
                    sign_up(name_counter = 0, email_counter = 0)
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

                if options == 1:
                    ...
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