import random as r
import string as s
def generate_password(length=8):
    # Define the characters to use in the password
    all_characters = s.ascii_letters + s.digits + s.punctuation
    
    # Use the random module to generate the password
    password = ''.join(r.choice(all_characters) for i in range(length))
    
    return password

password_length= int(input("Input the desired length of your password:"))


password = generate_password(password_length)
print("Generated password is: ", password)