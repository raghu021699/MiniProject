# Login & User Validation

login_data = {
    "username": "admin",
    "password": "12345"
}

input_username = input("Enter username: ")
input_password = input("Enter password: ")

if input_username == login_data["username"] and input_password == login_data["password"]:
    print("Login Successful")
else:
    print("Login Failed. Invalid username or password.")