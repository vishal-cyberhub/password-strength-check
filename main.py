import re

def check_pass_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Password should be at least 8 characters long.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one lowercase letter.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one uppercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one digit.")

    if re.search(r"[-&!@#$%^*+()]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


password = input("Enter your password: ")
strength, suggestions = check_pass_strength(password)
print("Password Strength:", strength)

if suggestions:
    print("suggestions:")
    for n in suggestions:
        print("-"+n)