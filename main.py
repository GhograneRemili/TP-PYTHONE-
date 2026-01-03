from auth import AuthService

auth = AuthService()

print("1- Register")
print("2- Login")

choice = input("Choose: ")

username = input("Username: ")
password = input("Password: ")

if choice == "1":
    auth.register(username, password)
    print("Registration successful ✅")
else:
    if auth.login(username, password):
        print("Login successful ✅")
    else:
        print("Login failed ❌")