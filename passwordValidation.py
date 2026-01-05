correct_pswd = "Manish@12"
attempts = 3

for i in range(attempts):
    password = input("Enter Your Passowrd: ")
    
    if password == correct_pswd:
        print("Login Successful!")
        break
    else:
        print("Incorrect Password. Attempts left: ", attempts - i -1)

else:
    print("Account Locked")