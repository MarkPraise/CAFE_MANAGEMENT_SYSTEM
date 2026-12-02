from cryptography.fernet import Fernet

key = Fernet.generate_key()

with open("SECRET_ENV.txt","wb") as file:
    file.write(key)