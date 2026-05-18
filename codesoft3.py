import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("Password Generator")
    
    length = int(input("Enter password length: "))
    
    if length <= 0:
        print("Please enter a valid length!")
        return
    
    password = generate_password(length)
    print("Generated Password:", password)

main()
