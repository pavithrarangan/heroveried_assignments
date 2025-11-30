def check_password_strength(password):
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    # Check each character
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char.isascii():
            has_special = True

    # Check all conditions
    if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
        return True
    else:
        return False

user_password = input("Enter your password: ")

if check_password_strength(user_password):
    print("Your password is strong!")
else:
    print(" Your password weak. Make sure it has:")
    print("- At least 8 characters")
    print("- Contains both Uppercase and lowercase")
    print("- At least one number")
    print("- At least one special character")