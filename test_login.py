from database.connection import authenticate_user


print("Testing database login...")
print()

user = authenticate_user(
    "admin",
    "admin123"
)

print("Returned value:")
print(user)

print()

if user:
    print("LOGIN TEST SUCCESSFUL")
    print("Username:", user["username"])
    print("Full Name:", user["full_name"])
    print("Role:", user["role"])
    print("Active:", user["is_active"])
else:
    print("LOGIN TEST FAILED")