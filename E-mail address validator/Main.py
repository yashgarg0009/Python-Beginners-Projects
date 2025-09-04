# project to master conditional statements :)

# Email Validation Project using Conditional Statements
# This project checks if an email is valid based on common rules:
# - Allowed: letters, digits, hyphen (-)
# - Cannot start or end with a hyphen (-)
# - Dots allowed only for separating subdomains
# - Total length must be between 1 and 253 characters


email = input("Enter Your E-mail to check if it is valid or not : ")

if len(email) >= 6:   # Rule 1: Email must be at least 6 characters
    if email[0].isalpha():   # Rule 2: First character must be a letter
        if "@" in email and email.count("@") == 1:   # Rule 3: Must contain exactly one @
            if (email[-4] == "." or email[-3] == "."):   # Rule 4: Must have a dot at proper place (.com / .in etc.)
                if " " not in email:   # Rule 5: No spaces allowed
                    print("✅ Valid Email")
                else:
                    print("❌ Invalid Email: Email contains spaces")
            else:
                print("❌ Invalid Email: '.' not at the correct position")
        else:
            print("❌ Invalid Email: Must contain exactly one '@'")
    else:
        print("❌ Invalid Email: First character must be a letter")
else:
    print("❌ Invalid Email: Length must be at least 6 characters")
