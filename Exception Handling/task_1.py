import re

# # custom exception 
# class PasswordError(Exception):
#     def __init__(self, message):
#         super().__init__(message)

# class LoginError(Exception):
#     def __init__(self, message):
#         super().__init__(message)

# # signup class
# class SignUp:
#     def __init__(self, fn, ln, un, pwd):
#         self.fn = fn
#         self.ln = ln
#         self.un = un
#         self.pwd = self.validate_password(pwd)

#     def validate_password(self, pwd):
#         # using regex
#         pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,16}$'

#         if not re.match(pattern, pwd):
#             raise PasswordError(
#                 "\nPassword must contain:\n"
#                 "- 8 to 16 characters\n"
#                 "- At least one lowercase letter\n"
#                 "- At least one uppercase letter\n"
#                 "- At least one digit\n"
#                 "- At least one special character (@#$%^&+=!)\n"
#             )
#         return pwd


# # signin class
# class SignIn:
#     def __init__(self, un, pwd):
#         self.un = un
#         self.pwd = pwd

#     def loginCheck(self, signup_obj):
#         if self.un != signup_obj.un or self.pwd != signup_obj.pwd:
#             raise LoginError("\nLogin failed: Invalid username or password")
#         else:
#             print(f"\nWelcome {signup_obj.fn} {signup_obj.ln}! Login Successful.")



# # main
# print("\n-------signup-------")

# fn = input("Enter First Name: ")
# ln = input("Enter Last Name: ")
# un = input("Enter Username: ")

# # Password Validation With retry
# while True:
#     try:
#         pwd = input("Enter Password: ")
#         signup = SignUp(fn, ln, un, pwd)
#         print("\nSignUp Successful!")
#         break  # valid password → exit loop
#     except PasswordError as pe:
#         print(pe)
#         print("Please try again...\n")


# print("\n------signin---------")
# un_input = input("Enter Username: ")
# pwd_input = input("Enter Password: ")

# signin = SignIn(un_input, pwd_input)

# try:
#     signin.loginCheck(signup)
# except LoginError as le:
#     print(le)









# Custom Exception Classes
class PasswordError(Exception):
    pass

class LoginError(Exception):
    pass


# password validation
def validate_password(pwd):
    if len(pwd) < 8:
        raise PasswordError("Password must contain minimum 8 characters!")

    if len(pwd) > 16:
        raise PasswordError("Password must not exceed 16 characters!")

    if not any(ch.islower() for ch in pwd):
        raise PasswordError("Password must contain at least ONE lowercase letter!")

    if not any(ch.isupper() for ch in pwd):
        raise PasswordError("Password must contain at least ONE uppercase letter!")

    if not any(ch.isdigit() for ch in pwd):
        raise PasswordError("Password must contain at least ONE digit!")

    special = "!@#$%^&*()_-+=<>?/{}[]|~"
    if not any(ch in special for ch in pwd):
        raise PasswordError("Password must contain at least ONE special character!")

    return True


# def validate_password(pwd):
#         # using regex
#         pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,16}$'

#         if not re.match(pattern, pwd):
#             raise PasswordError(
#                 "\nPassword must contain:\n"
#                 "- 8 to 16 characters\n"
#                 "- At least one lowercase letter\n"
#                 "- At least one uppercase letter\n"
#                 "- At least one digit\n"
#                 "- At least one special character (@#$%^&+=!)\n"
#             )
#         return pwd

# Parent Class – User (for inheritance)
class User:
    def __init__(self, un, pwd):
        self.un = un
        self.pwd = pwd


# Child Class – SignUp
class SignUp(User):
    def __init__(self, fn, ln, un, pwd):
        super().__init__(un, pwd)
        self.fn = fn
        self.ln = ln


# Child Class – SignIn
class SignIn(User):
    def loginCheck(self, signup_obj):
        if self.un != signup_obj.un or self.pwd != signup_obj.pwd:
            raise LoginError("Invalid Username or Password!")
        else:
            print(f"\n Welcome {signup_obj.fn} {signup_obj.ln} — Login Successful!")



# MAIN PROGRAM
# ---------- SIGN UP PROCESS ----------
while True:
    try:
        print("------ SIGN UP ------")
        fn = input("Enter First Name: ")
        ln = input("Enter Last Name: ")
        un = input("Enter Username: ")
        pwd = input("Create Password: ")

        validate_password(pwd)  # call

        signup = SignUp(fn, ln, un, pwd)
        print("\n Account Created Successfully!\n")
        break

    except PasswordError as pe:
        print(pe)
        print("Please try again.\n")


# ---------- SIGN IN PROCESS ----------
while True:
    try:
        print("------ SIGN IN ------")
        un2 = input("Enter Username: ")
        pwd2 = input("Enter Password: ")

        signin = SignIn(un2, pwd2)
        signin.loginCheck(signup)  # Compare

        break  

    except LoginError as le:
        print(le)
        print("Please try again.\n")
