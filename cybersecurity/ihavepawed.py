import requests
import hashlib

# Read the file containing usernames and passwords
with open('password.txt', 'r') as f:
    for line in f:
        # Split the line into username and password
        username, password = line.strip().split(',')

        # Hash the password using SHA-1 algorithm
        password_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()

        # Make a request to "Have I Been Pwned" API to check if the password has been leaked
        response = requests.get(f"https://api.pwnedpasswords.com/range/{password_hash[:5]}")

        # If the response status code is 200, it means the password has been leaked
        if response.status_code == 200:
            # Get the list of hashes of leaked passwords that start with the same 5 characters as the input password
            hashes = [line.split(':') for line in response.text.splitlines()]

            # Check if the hash of the input password matches any of the leaked password hashes
            for h, count in hashes:
                if password_hash[5:] == h:
                    print(f"Password for user {username} has been leaked {count} times.")
                    break
        else:
            print(f"Could not check password for user {username}.")

#check if the email had pawned or not by using ihavepawned website.
#we can get the api of the ihavepawned site and we are trying to 
#incorporate through python with django.

#To import api we need to call the api module and we can use the HTTP methods
#like GET, POST, UPDATE, DELETE to access the current api through Python.
#unlike other language python is very easy to code and it is a syntax free
#language. so all kind of security and networking related programming can
#be achieved through this language.

#There are so many inbuilt modules are available in python, so it is easy to 
#access the module by external installing through the command as "pip install module_name"
#so automatically all the external modules can be imported through this command.
#Try to connect with robotics or aritificial intelligence python will be more helpful
