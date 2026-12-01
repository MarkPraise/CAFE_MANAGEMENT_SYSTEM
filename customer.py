import re
from cryptography.fernet import Fernet
import json

class Customer:
    key = ""
    with open("SECRET_ENV.txt","rb") as file:
        key = file.read().strip()

    cipher = Fernet(key)

    def __init__(self,name,email,password):
        self.name = name
        self.email = email
        self.password = password

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if name:
            self._name = name
        else: raise ValueError("Missing Name")

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, email):
        if self.validate_email(email):
            self._email = email
        else:
            raise ValueError("The string is not an email")

    @staticmethod
    def validate_email(email):
        pattern = r"\w+@\w+\.com$"
        if re.match(pattern,email):
             return True
        else: return False
        
        
    @property
    def password(self):
        return self._password
    
    @password.setter
    def password(self, password):
            password = self.hashed_password(password)
            
            self._password = password

    @classmethod
    def hashed_password(cls, password):
        return cls.cipher.encrypt(password.encode())

    @classmethod
    def authenticate_user(cls,name,password):
        with open("customers.json","r") as file:
            try:
                json_data = json.load(file)
                
                return bool(list(filter(lambda user: cls.cipher.decrypt(user["password"]).decode() == password and user["name"]== name,json_data)))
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

            customer = {"name":self.name, "email":self.email, "password":self.password.decode()}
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







