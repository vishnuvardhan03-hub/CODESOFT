import random
import string

def generate_password(length, use_digits=True, use_special=True):
    # Base character set: lowercase letters
    characters = string.ascii_lowercase
    
    # Add uppercase, digits, and symbols based on preference
    characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    # Randomly select characters from the pool
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("====Python Password Generator====")
    
    try:
        # User Input: Length
        length = int(input("Enter the desired password length: "))
        
        if length < 4:
            print("Security Tip: Passwords should ideally be at least 12 characters.")
        
        # Generate and Display
        new_password = generate_password(length)
        print(f"\nYour generated password is: {new_password}")
        
    except ValueError:
        print("Invalid input. Please enter a numerical value for the length.")

if __name__ == "__main__":
    main()
