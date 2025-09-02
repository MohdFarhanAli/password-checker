import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Length check
    if len(password) >= 8:
        strength += 1
    if len(password) >= 12:
        strength += 1

    # Character checks
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Remarks
    if strength <= 2:
        remarks = "Weak password ❌"
    elif strength <= 4:
        remarks = "Moderate password ⚠️"
    else:
        remarks = "Strong password ✅"

    return strength, remarks


if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, remarks = check_password_strength(pwd)
    print(f"\nPassword Strength Score: {strength}/6")
    print(f"Remarks: {remarks}")
