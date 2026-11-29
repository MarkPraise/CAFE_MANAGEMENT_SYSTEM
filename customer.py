import re
from passlib.context import CryptContext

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
    def email(self,email):
        pattern = r"\w+@\w+\.com$"
        if re.match(pattern,email):
            self._email = self.hashed_password(email)
        else:
            raise ValueError("The string is not an email")
        
    @property
    def password(self):
        return self._password
    
    @password.setter
    def name(self, password):
        self._password = password

    @staticmethod
    def hashed_password(password):
        context = CryptContext(schemes=["sha512_crypt"])
        return context.hash(password)
