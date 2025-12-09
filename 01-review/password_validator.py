"""
Problem 2: Password Validator

Check passwords against security requirements.
Print validation results clearly.
"""

passwords_to_test = [
    "password",
    "Password1",
    "pass",
    "MySecurePass2024",
    "ALLCAPS123"
]

# Your code here
# Think about:
# - How do you check string length?
# - How do you detect if a string contains numbers?
# - How do you check for uppercase/lowercase letters?
# - Can you avoid checking the same thing multiple times?
password = input("Enter password")
result = password

errors =[]

if len(password) < 9:
    errors.append("password must be at least 9 letters")

    if not any (char.isupper() for char in password):
        errors.append("password must contain at least one uppercase")

    if not any (char.isdigit() for char in password):
        errors.append("password must contain at least one digit")

        if errors:
            print("errors")
        else:
            print("password is valid")
        
        
    
        