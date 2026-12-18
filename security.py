print("welcome to PySecurity system")

# sign up or login
choice = input("signup or login ? : \n")
create_password = None

if choice == "signup":
    name = input("what is your name : \n")
    create_password = input("create password : \n")
    confirm_password = input("confirm password : \n")

    if create_password != confirm_password:
        print("Passwords do not match")
elif choice == "login":
    password = input("password : \n")
    if create_password is not None and password == create_password:
        print("access granted ! \n ")
    else:
        print("alert - alert to https://python.org")

print("--------------------------------------------------------------------")
