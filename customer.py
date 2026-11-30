import re
from passlib.context import CryptContext
import json

class Customer:
    def __init__(self,name,email,password):
        self.name = name
        self.email = email
        self.password = password
        self.id = 0

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        self._name = name

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, email):
        pattern = r"\w+@\w+\.com$"
        if re.match(pattern,email):
            self._email = email
        else:
            raise ValueError("The string is not an email")
        
    @property
    def password(self):
        return self._password
    
    @password.setter
    def password(self, password):
            password = self.hashed_password(password)
            
            self._password = password

    @staticmethod
    def hashed_password(password):
        context = CryptContext(schemes=["sha512_crypt"])
        return context.hash(password)

    @staticmethod
    def is_user_already_a_customer(name,email):
        with open("customers.json","r") as file:
            try:
                json_data = json.load(file)
                return bool(list(filter(lambda user: user["name"] == name and user["email"] == email, json_data)))
            except json.decoder.JSONDecodeError: return False
        
    @staticmethod
    def is_param_taken(value,param="name"):
        with open("customers.json","r") as file:
            try:
                json_data_names = map(lambda user: user[param],json.load(file))
                return value in json_data_names
            except json.decoder.JSONDecodeError: return False

    
    def save_customer_to_db(self):
        with open("customers.json","r+") as file:

            customer = {"id":self.id,"name":self.name, "email":self.email, "password":self.password,}
            try:
                customers = json.load(file)
                
            except json.decoder.JSONDecodeError:
                file.truncate()
                file.seek(0)
                json.dump([customer],file,indent=2)

            else:
                file.truncate()
                file.seek(0)
                customers.append(customer)
                json.dump(customers,file,indent=2)







