import hashlib as hash
def hash_password(password):
    # Encode the password as bytes
    password_bytes = password.encode('utf-8')
  
    # Use SHA-256 hash function to create a hash object
    hash_object = hash.sha256(password_bytes)
    print("Hash Objects",hash_object)
    # Get the hexadecimal representation of the hash
    password_hash = hash_object.hexdigest()
    
    return password_hash
 
password = input("Input your password: ")
hashed_password = hash_password (password)
print(f"Your hashed password is: {hashed_password}")